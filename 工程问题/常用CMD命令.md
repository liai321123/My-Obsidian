查看指定端口占用（如80）
`netstat -ano | findstr :80`

查看指定进程PID的信息
`tasklist | findstr 12345`

通过PID强制进程结束
`taskkill /F /PID 12345`
按进程名结束（如node）
`taskkill /F /IM node.exe`
