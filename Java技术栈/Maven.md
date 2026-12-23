在没有Maven的时代，程序员要手动下载Jar包、手动配置ClassPath
——Maven出来后——
不用手动导包->依赖管理->再pom.xml写三个配置，Maven自动把此jar包及所有依赖的jar包自动下载

Maven强制规定了项目的目录结构

一键打包运行->以前需要（编译：IDE中编译）（使用zip工具压缩为jar）->现在mvn clean package（组装jar包）

版本冲突->你的项目依赖了A、B库，A依赖某包1.0 B依赖某包2.0->Maven自动取最优