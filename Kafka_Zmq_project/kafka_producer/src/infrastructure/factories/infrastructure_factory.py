import os
from typing import List

from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.ikafka_manager import IKafkaManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.events.kafka_manager import KafkaManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.ievent_manager import IEventManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.events.event_manager import EventManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.config.xml_config_manager import XMLConfigManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.iconfig_manager import IConfigManager
from Kafka_Zmq_project.kafka_producer.src.globals.consts.const_strings import ConstStrings
from Kafka_Zmq_project.kafka_producer.src.infrastructure.factories.api_factory import ApiFactory
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.izmq_server_manager import IZmqServerManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.events.zmq_server_manager import ZmqServerManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.ilogger_manager import ILoggerManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.logger.logger_manager import LoggerManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.izmq_client_manager import IZmqClientManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.events.zmq_client_manager import ZmqClientManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.events.zmq_pub_sub_manager import ZmqPubSubManager
from Kafka_Zmq_project.kafka_producer.src.infrastructure.interfaces.izmq_pub_sub_manager import IZmqPubSubManager


class InfrastructureFactory:
    event_manager: IEventManager = None

    @staticmethod
    def create_config_manager(config_path: str) -> IConfigManager:
        return XMLConfigManager(config_path)

    @staticmethod
    def create_kafka_manager(config_manager: IConfigManager) -> IKafkaManager:
        return KafkaManager(config_manager)

    @staticmethod
    def create_event_manager() -> IEventManager:
        if InfrastructureFactory.event_manager is None:
            InfrastructureFactory.event_manager = EventManager()
        return InfrastructureFactory.event_manager

    @staticmethod
    def create_zmq_client_manager() -> IZmqClientManager:
        host = os.getenv(ConstStrings.ZMQ_SERVER_HOST)
        port = os.getenv(ConstStrings.ZMQ_SERVER_PORT)
        return ZmqClientManager(host, port)

    @staticmethod
    def create_zmq_pub_sub_manager(pub_host: str, pub_port: int, sub_host: str, sub_port: int) -> IZmqPubSubManager:
        return ZmqPubSubManager(pub_host, pub_port, sub_host, sub_port)

    @staticmethod
    def create_zmq_server_manager() -> IZmqServerManager:
        host = os.getenv(ConstStrings.ZMQ_SERVER_HOST)
        port = os.getenv(ConstStrings.ZMQ_SERVER_PORT)
        routers = ApiFactory.create_routers()
        return ZmqServerManager(host, port, routers).start()
