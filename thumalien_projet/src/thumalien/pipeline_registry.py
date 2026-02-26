"""Project pipelines."""
from typing import Dict

from kedro.framework.hooks import hook_impl
from kedro.framework.pipeline import Pipeline
from kedro.pipeline import node

from thumalien.pipelines import (
    data_ingestion,
    nlp_cleaning,
    fake_news_detection,
)


def register_pipelines() -> Dict[str, Pipeline]:
    """Register the project's pipelines.
    
    Returns:
        A mapping from a pipeline name to a ``Pipeline`` object.
    """
    nlp_pipeline = nlp_cleaning.create_pipeline()
    fake_news_pipeline = fake_news_detection.create_pipeline()
    
    return {
        "nlp_cleaning": nlp_pipeline,
        "fake_news": fake_news_pipeline,
        "__default__": nlp_pipeline + fake_news_pipeline,
    }
