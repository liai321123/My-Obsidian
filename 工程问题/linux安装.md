在虚拟网络编辑器中恢复默认配置
在命令行输入dhclient nes33像DHCP申请一个IP地址
再ip a查看ip地址
在/etc/sysconfig/network-scripts/下修改ifcfg-ens33的onboot=yes，确保每次自动配置

在下载docker时，遇到无法解析mirrorlist.centos.org
1,更换CentOS的YUM源
![[Pasted image 20260606131925.png]]
2,刷新缓存
![[Pasted image 20260606132057.png|697]]

## 安装Ubuntu
识别不到操作系统就删掉重建
1，装ssh，设置自启动
2，安装vim，设置永久行号

安装docker时，可能由于ubuntu和docker预编译源不对，从而找不到文件

网络【要解决虚拟机网络问题，首先虚拟机IP配置好，其次VMware桥接还有虚拟网卡设置配置好】：在/etc/netplan/01-network-manager-all.yaml设置本机的ip地址(与宿主机同一网段)