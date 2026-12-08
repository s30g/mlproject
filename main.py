from src.components.ingestion import DataIngestion
from src.components.ingestion import DataIngestionConfig

from src.components.transform import DataTransformation
from src.components.transform import DataTransformationConfig

from src.components.model_trainer import ModelTrainerConfig
from src.components.model_trainer import ModelTrainer

def main():
    print("Hello from mlproject!")
    obj=DataIngestion()
    train_data,test_data=obj.initiate_data_ingestion()

    data_transformation=DataTransformation()
    train_arr,test_arr,_=data_transformation.initiate_data_transformation(train_data,test_data)

    modeltrainer=ModelTrainer()
    print(modeltrainer.initiate_model_trainer(train_arr,test_arr))


if __name__ == "__main__":
    main()
