from prometheus_client import Gauge, start_http_server

gauge_metrics = {}

def init_prometheus(config):
    start_http_server(config['prometheus']['port'])

def update_metrics(stats_data):
    # print(f'[DEBUG] 接收到的stats_data类型: {type(stats_data)}')  # 调试类型（已关闭）
    # print(f'[DEBUG] 接收到的stats_data结构: {stats_data}')  # 调试结构（已关闭
    if not isinstance(stats_data, dict):
        return
    for room, room_data in stats_data.items():
        if not isinstance(room_data, dict):
            continue
        for key, value in room_data.items():
            # 转换百分比字符串为数值（如"50.23"→50.23）
            try:
                numeric_value = float(value) if isinstance(value, str) else value
            except (TypeError, ValueError):
                continue
            # 指标名添加房间标签
            metric_name = f'screeps_memory_{key}'
            if (room, key) not in gauge_metrics:
                gauge_metrics[(room, key)] = Gauge(
                    metric_name,
                    f'Screeps Memory {key} metric for room {room}',
                    ['room']  # 添加标签维度
                )
            gauge_metrics[(room, key)].labels(room=room).set(numeric_value)