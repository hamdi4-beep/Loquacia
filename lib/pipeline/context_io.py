from functools import wraps


def handle_context_io(stage_name):
    """
    Decorator to handle input/output management in the PipelineContext for personas.
    It adds:
    - The last 5 outputs of this stage.
    - The last 5 messages from the user.
    """

    def decorator(prepare_message_func):
        @wraps(prepare_message_func)
        def wrapper(self, context, *args, **kwargs):
            # Collect the input data from the context
            collected_data = context.collect_input_data(stage_name)

            # Build the assistant messages for each key in the input
            messages = []
            for key, value in collected_data.items():
                messages.append({
                    "role": "assistant",
                    "content": f"### {key}\n{value}"
                })

            # Add the last 5 outputs from this stage
            stage_history = context.flow.stage_histories.get(stage_name, [])
            if stage_history:
                history_content = "\n".join([f"- {output}" for output in stage_history[-5:]])
                messages.append({
                    "role": "assistant",
                    "content": f"### Last 5 Outputs for {stage_name}\n{history_content}"
                })

            # Add the last 5 user messages
            user_history = context.get_user_message_history()
            if user_history:
                user_history_content = "\n".join([f"- {msg}" for msg in user_history[-5:]])
                messages.append({
                    "role": "assistant",
                    "content": f"### Last 5 User Messages\n{user_history_content}"
                })

            # Add the user's message from the context
            messages.append({
                "role": "user",
                "content": context.message
            })

            # Call the original prepare_message function to let the persona customize additional messages if needed
            messages = prepare_message_func(self, context, messages, *args, **kwargs)

            # Store the generated messages in the context as output
            context.store_output(stage_name, messages)

            return messages

        return wrapper

    return decorator

