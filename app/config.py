from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    OPENSEARCH_HOST: str
    AWS_REGION: str


settings = Settings()