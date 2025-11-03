import os
import sys
import subprocess

def get_conda_envs():
    """获取当前激活的conda环境和默认conda环境"""
    # 当前激活的环境
    current_env = os.environ.get('CONDA_DEFAULT_ENV', '未激活任何conda环境')
    
    # 默认环境（base环境通常是默认环境）
    try:
        # 尝试通过conda命令获取默认环境
        result = subprocess.check_output(
            ['conda', 'config', '--show', 'default_env'],
            text=True,
            stderr=subprocess.STDOUT
        )
        default_env = result.strip().split(' = ')[1]
    except (subprocess.CalledProcessError, IndexError):
        # 如果获取失败，使用默认值
        default_env = 'base (默认)' if current_env == 'base' else 'base'
    
    return current_env, default_env

def get_python_version():
    """获取Python版本信息"""
    return sys.version.split()[0]

if __name__ == "__main__":
    current_env, default_env = get_conda_envs()
    python_version = get_python_version()
    
    print(f"当前激活的conda环境: {current_env}")
    print(f"默认conda环境: {default_env}")
    print(f"Python版本: {python_version}")
    print(f"当前工作目录: {os.getcwd()}")