# K230 SDK 参考

## SDK 目录结构

k230_sdk/
  src/
    linux/         - Linux kernel (RISC-V 64)
    rt-smart/      - RT-Thread Smart 内核
    big/           - 大核 (C908) 应用代码
    little/        - 小核 (C906) 应用代码
    common/        - 双核共享代码
  tools/
    toolchain/     - RISC-V 交叉编译工具链
    kconfig/       - 配置工具
  output/
    k230_canmv/
      images/      - 最终固件镜像 (.img)
      data/        - 根文件系统内容
  configs/
    k230_canmv_defconfig - CANMV 开发板默认配置

## 编译命令

在 Linux/WSL2 中执行：

完整编译（首次需要，耗时约 30-60 分钟）:
make CONF=k230_canmv_defconfig

只编译 linux kernel:
make linux -C src/linux

只编译小核 RTOS:
make rtos

清理编译产物:
make clean

## 工具链

K230 使用 RISC-V 64 位指令集 (rv64gc):
- k230_riscv64_unknown_linux_gnu- (Linux 应用编译)
- k230_riscv64_unknown_elf- (RTOS 编译)

## 固件输出

编译完成后关键产物:
- sysimage-sdcard.img - 完整 TF 卡固件镜像
- sysimage-nor.img    - NOR Flash 固件镜像
- sysimage-nand.img   - NAND Flash 固件镜像

## 双核架构

K230 双核异构:
- 大核 (C908, 1.6GHz): 运行 Linux, 负责主控和 AI 推理
- 小核 (C906, 800MHz): 运行 RT-Thread, 负责外设控制
- 双核间通过 mailbox/共享内存通信

## 常用调试命令

通过串口进入 Linux shell 后:
cat /proc/cpuinfo          # 查看 CPU 信息
free -m                    # 查看内存使用
cat /sys/kernel/debug/kpu/status  # 查看 KPU 状态
