#!/usr/bin/env python3
"""
LoRA训练脚本生成器
在Windows修改参数，生成ModelSpace可运行的命令
"""

def main():
    # === 在这里修改参数 ===
    config = {
        "model": "Qwen/Qwen2-8B-Base",
        "dataset": "alpaca_gpt4_zh",
        "lora_rank": 8,
        "batch_size": 2,
        "learning_rate": 5e-5,
        "num_epochs": 3,
        "output_dir": "./output",
    }
    # === 参数结束 ===
    
    # 生成训练命令
    cmd = f"""cd /mnt/workspace/LLaMA-Factory

python src/train_bash.py \\
  --stage sft \\
  --model_name_or_path {config['model']} \\
  --dataset {config['dataset']} \\
  --finetuning_type lora \\
  --lora_rank {config['lora_rank']} \\
  --output_dir {config['output_dir']} \\
  --per_device_train_batch_size {config['batch_size']} \\
  --gradient_accumulation_steps 8 \\
  --learning_rate {config['learning_rate']} \\
  --num_train_epochs {config['num_epochs']} \\
  --cutoff_len 1024 \\
  --fp16 \\
  --logging_steps 10 \\
  --save_steps 100
"""
    
    print("在ModelSpace上运行的命令:")
    print("=" * 60)
    print(cmd)
    print("=" * 60)
    
    # 保存为shell脚本
    with open("run_train.sh", "w", encoding="utf-8") as f:
        f.write("#!/bin/bash\n")
        f.write(cmd)
    
    print("✅ 命令已保存到: run_train.sh")
    print("\n使用方法:")
    print("1. 上传此目录到ModelSpace")
    print("2. 在ModelSpace上运行: bash run_train.sh")

if __name__ == "__main__":
    main()