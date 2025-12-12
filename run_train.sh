#!/bin/bash
cd /mnt/workspace/LLaMA-Factory

python src/train_bash.py \
  --stage sft \
  --model_name_or_path Qwen/Qwen2-8B-Base \
  --dataset alpaca_gpt4_zh \
  --finetuning_type lora \
  --lora_rank 8 \
  --output_dir ./output \
  --per_device_train_batch_size 2 \
  --gradient_accumulation_steps 8 \
  --learning_rate 5e-05 \
  --num_train_epochs 3 \
  --cutoff_len 1024 \
  --fp16 \
  --logging_steps 10 \
  --save_steps 100
