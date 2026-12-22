# Miku · 初音桌宠

![Miku 动画预览](Miku.gif)

## 换电脑使用

点击 **Code → Download ZIP**，完整解压。安装无需 Python 或管理员权限。

- Windows 双击 **install.cmd**。
- macOS 或 Linux 在解压目录执行 `sh install.sh`。

重启支持本地桌宠的 Codex，在宠物列表选择 Miku。安装程序只把 pet.json 和 spritesheet.png 放进 CODEX_HOME 下的 pets/miku，默认是 ~/.codex/pets/miku。重复安装会核对内容，同名但内容不同会停止。卸载时移走这个目录即可。

本地版遵循 [OpenAI 的 9 行格式](https://github.com/openai/skills/blob/main/skills/.curated/hatch-pet/references/codex-pet-contract.md)，提供 9 组动作。GIF 末尾的 16 向注视只在完整版中提供。

## Pets 完整版

在同一账号的 Pets 列表先找 Miku。如需恢复，把 **Miku-v2.png** 附给支持 Pets 插件的对话，发送「请先检查我的宠物列表，已有 Miku 就直接选中，否则校验并用附件创建、选中 Miku」。本地脚本不会登录账号或修改云端选择。

## 编辑和重建

解压 source.zip 到本目录，确保 source/frames.zip 存在。source/decoded 包含透明原画、动作条和视线源图。prompts 和 references 保存生成说明与参考素材。fit.py 是原始缩放步骤的记录，仅对提取后的临时 frames 目录使用一次。无需重新生成图像就能重建。

使用 Python 3.10+，执行以下命令。

```sh
python -m pip install Pillow imageio-ffmpeg
python build.py --check
python preview.py build/Miku-v2.png
```

74 张透明帧按行和列从 00 编号。修改时将对应的 192×208 PNG 放到 source/frames/行号/列号.png，例如 source/frames/00/00.png。运行 python build.py，两个新图集会写入 build。预览输出在 build/preview。--check 用于核对未修改的原版。确认效果后再替换安装包里的图集。

个人使用的非官方同人桌宠。未包含歌曲、播放截图或账号凭据。
