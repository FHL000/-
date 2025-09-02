from subprocess import call
import torch


input = input("请选择生成五言诗还是七言诗（5/7）：")

if input == '5':
    call(["python", "torch_古诗生成_3_5.py"])
elif input == '7':
    call(["python", "torch_古诗生成_3_7.py"])
else:
    print("error")