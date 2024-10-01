import os
from lib.pipeline_stages import ContextAssessmentStage, PraiseStage, ResponseStage, WhatIDidWrongStage, TagsStage, \
    ContextLossWarningsStage, ReasoningTOCStage
from lib.ploink_flow import PloinkFlow
from lib.mistral import MistralAPIClient
from lib.personas import ContextAssessmentPersona, PraisePersona, ResponsePersona, WhatIDidWrongLastTimePersona, \
    TagsPersona, ContextLossWarningsPersona, TOCReasoningPersona
from lib.utils import change_to_project_root

# Ensure we are in the correct directory
change_to_project_root()

# Set up vault path and variable path for the wordlists
vault_path = "./Ploink"
var_path = "./var/wordlists"  # Path to the JSON files

# Create the Mistral API client
mistral_client = MistralAPIClient()

# Create the necessary Personas for each stage
context_assessment_persona = ContextAssessmentPersona()
praise_persona = PraisePersona()
response_persona = ResponsePersona()
what_i_did_wrong_persona = WhatIDidWrongLastTimePersona()
tags_persona = TagsPersona()
context_loss_warnings_persona = ContextLossWarningsPersona()
toc_reasoning_persona = TOCReasoningPersona()

# Create the PloinkFlow object
ploink_flow = PloinkFlow(vault_path, var_path)

# Add the stages, each integrated with its corresponding persona and the Mistral API client
ploink_flow.add_stage(ContextAssessmentStage(mistral_client, context_assessment_persona))
ploink_flow.add_stage(WhatIDidWrongStage(mistral_client, what_i_did_wrong_persona))
ploink_flow.add_stage(PraiseStage(mistral_client, praise_persona))
ploink_flow.add_stage(ReasoningTOCStage(mistral_client, toc_reasoning_persona))
ploink_flow.add_stage(ResponseStage(mistral_client, response_persona))
ploink_flow.add_stage(ContextLossWarningsStage(mistral_client, context_loss_warnings_persona))
ploink_flow.add_stage(TagsStage(mistral_client, tags_persona))

if __name__ == '__main__':
    # Run the pipeline with user input
    user_input = input("Say Something:")
    ploink_flow.run(user_input)
