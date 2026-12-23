在使用Tare的过程中，命令agent为我搭建不同语言的环境，其中不难发现有一个名为.vscode的目录；

该目录存放 配置文件(vscode内核的向导)，告诉vscode内核去调用什么插件什么工具，去通过系统间接调用不同语言编译工具； 

```
C++使用编译过程中
1. 你按 F5
2. VS Code 内核读 launch.json，发现 type: "cppdbg"
3. 内核把请求交给注册了 cppdbg 的 C/C++ 扩展
4. 扩展读 launch.json：
   - preLaunchTask: "build-cpp" → 先让内核跑 tasks.json 里的构建任务
5. 内核按 tasks.json 执行：g++ -g main.cpp -o main
   （这一步是内核直接 spawn 进程，不经过扩展）
6. 编译完成后，扩展启动 cppdbg 调试适配器
7. 适配器再启动 gdb，加载 main
8. 内核调试 UI ↔ DAP ↔ cppdbg ↔ gdb，完成断点、单步
```
