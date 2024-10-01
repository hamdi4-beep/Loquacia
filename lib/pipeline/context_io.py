from functools import wraps


def handle_context_io(stage_name):
    """
    Decorator to handle input/output management in the PipelineContext for personas.
    Adds a message for each key in the inputs with the format:
    ### Key
    value
    Also adds the user's message at the end.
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
