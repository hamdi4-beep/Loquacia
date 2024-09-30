import os

from lib.pipeline_stages import ContextAssessmentStage, PraiseStage, ResponseStage, WhatIDidWrongStage, TagsStage, \
    ContextLossWarningsStage, ReasoningTOCStage
from lib.ploink_flow import PloinkFlow

if 'var' not in os.listdir():
    os.chdir('..')

# Example usage
vault_path = "./Ploink"
var_path = "./var/wordlists"  # Path to the JSON files
ploink_flow = PloinkFlow(vault_path, var_path)  # Creating the PloinkFlow object

# Stages
ploink_flow.add_stage(ContextAssessmentStage("ContextAssessmentStage"))
ploink_flow.add_stage(WhatIDidWrongStage("WhatIDidWrongStage"))
ploink_flow.add_stage(PraiseStage("PraiseStage"))
ploink_flow.add_stage(ReasoningTOCStage("ReasoningTOCStage"))
ploink_flow.add_stage(ResponseStage("ResponseStage"))
ploink_flow.add_stage(ContextLossWarningsStage("ContextLossWarningsStage"))  # Add this stage before TagsStage
ploink_flow.add_stage(TagsStage("TagsStage"))

if __name__ == '__main__':

    # Run the pipeline with user input
    user_input = input("Say Something:")
    ploink_flow.run(user_input)