import yaml
import datetime
from apscheduler.schedulers.blocking import BlockingScheduler
from screeps_client import get_screeps_memory
from prom_exporter import init_prometheus, update_metrics

# 加载配置
def load_config():
    try:
        with open('config.yaml', 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f'加载配置失败: {str(e)}')
        raise

if __name__ == '__main__':
    config = load_config()
    init_prometheus(config)
    
    # 定义定时任务
    def fetch_and_update():
        try:
            state_data = get_screeps_memory(config)
            update_metrics(state_data)
            print(f'数据更新完成，时间: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        except Exception as e:
            print(f'任务执行失败: {str(e)}')
    
    # 启动调度器
    scheduler = BlockingScheduler()
    scheduler.add_job(fetch_and_update, 'interval', seconds=config['interval'])
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        pass