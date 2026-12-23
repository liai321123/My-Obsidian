Docker：docker本质是一个将个人项目环境打包进一个空间里的容器，可以使大家不用倒腾环境的一个工具
下载docker desktop
1，打开windows的虚拟化(平台)服务
2，打开power shell命令wsl --install-->此是一个windows内的linux虚拟机
3，打开docker desktop->命令行可用docker

RAGFlow：是一个大模型+本地资料的专属问答AI
1，打开docker desktop
2，打开Power shell->命令git clone https://github.com/infiniflow/ragflow.git ，下载慢了，去设置一下国内镜像代理
3，启动服务器->docker compose -f docker-compose.yml up -d
4，查看状态->docker logs -f docker-ragflow-cpu-1

Ollama：为了节省token产生的费用，本地用自己的算力进行对话
官网下载Ollama
1，打开命令行->ollama run qwen3:4b
2，等待，下载完成

如何在RAGFlow使用Ollama：在RAGFlow中使用模型中选择Ollama，输入名称qwen3:4b，url填写http://host.docker.internal:11434，最大token数8192，不需填写API-Key

初步使用心得：在deepseek充值了10元token，一个对话耗费0.1<元；使用本地部署的qwen3.5完全卡死，15GB内存，后续几分钟一个回答，逐渐良好；使用本地的qwen3:4b在知识库没有数据的情况下，10GB内存，GPU使用<80%，1分钟回答