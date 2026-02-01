# 使用 AWS 官方 Lambda Python 运行时镜像（Python 3.9 可换 3.11）
FROM public.ecr.aws/lambda/python:3.9

# 安装依赖
COPY requirements.txt .
RUN pip install -r requirements.txt

# 拷贝完整项目代码到容器中
COPY . .

# 指定 Lambda handler（文件名.函数名）
CMD ["lambda_function.lambda_handler"]
