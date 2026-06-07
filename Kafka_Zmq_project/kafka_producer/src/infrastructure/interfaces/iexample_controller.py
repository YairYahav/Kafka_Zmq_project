from abc import ABC, abstractmethod
from typing import Dict

from Kafka_Zmq_project.kafka_producer.src.model.data_classes.zmq_response import ZmqResponse


class IExampleController(ABC):
    @abstractmethod
    def example_function(self, data: Dict | None = None) -> ZmqResponse:
        pass
