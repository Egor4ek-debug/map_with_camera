from kombu import Exchange, Queue

broker_url = "amqp://guest:guest@rabbitmq:5672//"
result_backend = None

task_queues = [
    Queue("default", Exchange("default"), routing_key="default"),
]

task_default_queue = "default"
task_default_exchange = "default"
task_default_routing_key = "default"

task_serializer = "json"
result_serializer = "json"
accept_content = ["json"]

timezone = "UTC"
enable_utc = True
