# Screeps Prometheus Exporter

将 **Screeps**（一款编程型 MMO 即时战略游戏）的实时游戏统计数据导出为 **Prometheus** 指标，方便配合 Grafana 等工具进行可视化监控。

## 📋 项目结构

```
.
├── main.py                # 程序主入口，定时调度任务
├── screeps_client.py      # Screeps API 客户端，获取游戏 Memory 数据
├── prom_exporter.py       # Prometheus 指标导出器
├── module.statescanner.js # Screeps 游戏端脚本，用于收集并写入统计数据到 Memory
├── config.yaml            # 配置文件
├── requirements.txt       # Python 依赖
├── start.bat              # Windows 启动脚本
├── start.sh               # Linux/Mac 启动脚本
└── README.md              # 本文件
```

## 🚀 工作原理

### 数据流

```
┌──────────────────┐      ┌──────────────────┐      ┌───────────────────┐
│  Screeps 游戏端   │      │  Python 导出器    │      │  Prometheus       │
│                  │      │                  │      │                   │
│ stateScanner.js  │ ──→  │ screeps_client   │ ──→  │ /metrics 端点     │
│ 写入 Memory.stats│      │ 定时拉取数据      │      │ (默认端口 9091)    │
└──────────────────┘      └──────────────────┘      └───────────────────┘
```

1. 在 Screeps 游戏中部署 `module.statescanner.js`，该脚本会定期将房间统计信息写入 `Memory.stats`。
2. Python 导出器通过 Screeps API 定时（默认每 65 秒）拉取 `Memory.stats` 数据。
3. 拉取到的数据被解析并注册为 Prometheus Gauges 指标。
4. Prometheus 可以抓取 `/metrics` 端点以收集数据，供 Grafana 等工具展示。

### 采集的指标

每条指标均带有 `room` 标签，标识所属房间。示例指标：

- `screeps_memory_gcl` — 全局控制等级进度百分比
- `screeps_memory_gclLevel` — 全局控制等级
- `screeps_memory_gpl` — 全局声望等级进度百分比
- `screeps_memory_gplLevel` — 全局声望等级
- `screeps_memory_cpu` — 当前 tick CPU 消耗
- `screeps_memory_maxCpu` — 最大 CPU 消耗
- `screeps_memory_roomEnergy` — 房间当前能量
- `screeps_memory_roomCapacityEnergy` — 房间能量上限

> 指标名称根据 Screeps Memory 中存储的 key 动态生成，您可以通过修改 `module.statescanner.js` 自由扩展。

## 🛠 安装与使用

### 1. Screeps 游戏端部署

将 `module.statescanner.js` 上传到您的 Screeps 游戏代码中，并在主循环中调用：

```javascript
// 在 main.js 中
const stateScanner = require('module.statescanner');
module.exports.loop = function() {
    // ... 其他逻辑
    stateScanner.run(Game.spawns['Spawn1'].room.controller);
};
```

### 2. 配置

编辑 `config.yaml`：

```yaml
screeps:
  api_url: "https://screeps.com/api/user/memory"   # Screeps API 地址
  token: "your-api-token-here"                      # 从 https://screeps.com/a/#!/account 获取
  memory_path: "stats"                              # Memory 路径
  shard: "shard3"                                   # 游戏分片

prometheus:
  port: 9091                                        # Prometheus HTTP 端口

interval: 65                                        # 拉取间隔（秒）
```

### 3. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 4. 启动

**Windows：**
```bash
start.bat
```

**Linux/Mac：**
```bash
chmod +x start.sh && ./start.sh
```

**或直接运行：**
```bash
python main.py
```

### 5. 配置 Prometheus 抓取

在 `prometheus.yml` 中添加：

```yaml
scrape_configs:
  - job_name: 'screeps'
    static_configs:
      - targets: ['localhost:9091']
```

## ⚙️ 配置详解

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `screeps.api_url` | Screeps Memory API 地址 | `https://screeps.com/api/user/memory` |
| `screeps.token` | API 认证令牌 | — |
| `screeps.token_type` | 令牌传递方式，`header`（X-Token 头）或 `param`（`_token` 参数） | `param` |
| `screeps.memory_path` | 要读取的 Memory 路径 | `stats` |
| `screeps.shard` | 游戏分片 | `shard3` |
| `prometheus.port` | Prometheus HTTP 服务端口 | `9091` |
| `interval` | 数据拉取间隔（秒） | `65` |

## 📦 依赖

- `requests` — HTTP 客户端
- `pyyaml` — YAML 配置解析
- `prometheus-client` — Prometheus 指标注册与 HTTP 服务
- `apscheduler` — 定时任务调度

## 📜 许可

MIT
