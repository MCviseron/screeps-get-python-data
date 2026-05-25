import requests

def get_screeps_memory(config):
    screeps_config = config['screeps']
    token_type = screeps_config.get('token_type', 'param')  # 可选值：'header'（X-Token头）或'param'（_token参数）

    if token_type == 'header':
        headers = {"X-Token": screeps_config['token']}
        params = {
            "path": screeps_config['memory_path'],
            "shard": screeps_config['shard']
        }
    else:
        headers = {}
        params = {
            "path": screeps_config['memory_path'],
            "shard": screeps_config['shard'],
            "_token": screeps_config['token']
        }

    response = requests.get(screeps_config['api_url'], headers=headers, params=params)
    # print(f'[DEBUG] API响应内容: {response.json()}')  # 添加调试日志
    response.raise_for_status()
    data = response.json().get('data')
    if isinstance(data, str) and data.startswith('gz:'):
        import gzip
        import base64
        compressed_data = base64.b64decode(data[3:])
        decompressed_data = gzip.decompress(compressed_data)
        import json
        return json.loads(decompressed_data.decode('utf-8'))  # 解压后解析为JSON字典
    return data
