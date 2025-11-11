from pydantic import BaseModel


class CatalogConfig(BaseModel):
    catalog: str = "house_catalog"
    bronze_schema: str = "bronze"
    silver_schema: str = "silver"
    gold_schema: str = "gold"
    source_schema: str = "source"


class DataSets(BaseModel):
    train: str = "train_table"
    test: str = "test_table"


class Congif(BaseModel):
    Catalog: CatalogConfig = CatalogConfig()
    Data: DataSets = DataSets()


config = Congif()
