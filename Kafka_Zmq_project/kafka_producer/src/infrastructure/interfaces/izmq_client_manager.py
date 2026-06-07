from abc import ABC, abstractmethod

from Kafka_Zmq_project.kafka_producer.src.model.data_classes.zmq_request import ZmqRequest
from Kafka_Zmq_project.kafka_producer.src.model.data_classes.zmq_response import ZmqResponse


class IZmqClientManager(ABC):
    @abstractmethod
    def start(self) -> None:
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def send_request(self, request: ZmqRequest) -> ZmqResponse:
        pass
