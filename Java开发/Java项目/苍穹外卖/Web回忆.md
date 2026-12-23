Cookie(存在客户端的小纸条 被篡改、被偷看信息)->Session(后端开辟一个柜子 客户端在小纸条记录柜子ID)->JWT(个人凭证 轻量可证明)

Nginx【提供反向代理 将客户端上显示的api在内部映射真实api 去访问tomcat】【提供缓存，将相同api的结果保存直接提供，减少查询次数】【nginx可以将请求平均分发给多个后端】

配置反向代理
![[Pasted image 20260530182057.png]]

配置权重
![[Pasted image 20260530181946.png]]

MD5【加密不可逆 密码存储 检索时再计算撞库】

Swagger-Knife4j【在后端项目动态生成接口文档/doc.html 后端后期测试接口使用
-ApiFox设计阶段使用 管理和维护接口】
Swagger-API文档接口命名
![[Pasted image 20260531095941.png]]![[Pasted image 20260531100000.png]]

Redis【对于Mysql的补充，内存的key-value存储，适合热点存储】