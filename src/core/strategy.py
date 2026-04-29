from abc import ABC, abstractmethod
import json
from datetime import datetime

class IOutputStrategy(ABC):
    """Інтерфейс для стратегії виводу даних"""
    @abstractmethod
    def output(self, message: str) -> None:
        pass

class ConsoleOutputStrategy(IOutputStrategy):
    """Стратегія виводу повідомлень у стандартну консоль"""
    def output(self, message: str) -> None:
        print(f"[CONSOLE] {message}")

class KafkaOutputStrategy(IOutputStrategy):
    """Стратегія відправки повідомлень у Apache Kafka"""
    def __init__(self, broker: str, topic: str):
        from kafka import KafkaProducer
        self.topic = topic
        self.producer = KafkaProducer(
            bootstrap_servers=[broker],
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

    def output(self, message: str) -> None:
        payload = {
            "timestamp": datetime.now().isoformat(),
            "message": message
        }
        self.producer.send(self.topic, payload)
        self.producer.flush()
        print(f"[KAFKA -> {self.topic}] Відправлено повідомлення.")