# 浩瀚 · HAOHAN

**一个围绕真实任务设计的个人 AI 智能体。**

[在线体验](https://haohan.xiaoxing-pares.top/) · [快速上手](https://haohan.xiaoxing-pares.top/start/) · [观看真实操作演示](https://haohan.xiaoxing-pares.top/start/media/haohan-tutorial.mp4)

浩瀚希望让 AI 不只是回答问题，而是理解目标、拆解任务、展示执行过程，并在人需要做决定时停下来等待确认。

## 为什么做浩瀚？

- **任务有过程**：从自然语言目标到计划、执行进度和结果，不把失败伪装成成功。
- **权限有边界**：涉及文件写入及对外动作时明确展示待确认内容，由用户决定是否继续。
- **使用有选择**：提供云端体验与本地智能体的设计路线；具体功能及模型可用性以当前界面为准。

## 体验指南

1. 打开[在线体验](https://haohan.xiaoxing-pares.top/)，按页面提示注册或登录。
2. 先尝试一个轻量任务，例如「把一次学习任务拆成三个可执行步骤」。
3. 观察任务进度、结果与确认交互。需要帮助时可查看[上手视频](https://haohan.xiaoxing-pares.top/start/)。

## 一个独立的可运行示例

下面是用于理解「用户确认后才执行」的教学示例，不是浩瀚生产源码，也不会联网、读取文件或操作电脑。使用 Python 3 保存并运行即可。

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Task:
    target: str
    action: str

def simulate(task: Task, approved: bool) -> str:
    if not approved:
        return "Cancelled: nothing executed"
    return f"Simulated execution: {task.action} -> {task.target}"

if __name__ == "__main__":
    task = Task("sample.txt", "prepare a draft")
    print(f"Proposed: {task.action} -> {task.target}")
    confirmed = input("Approve simulated task? [y/N] ").strip().lower() == "y"
    print(simulate(task, confirmed))
```

## 反馈与进展

这个仓库用于公开展示、交流和收集反馈；完整业务源码、生产配置与用户数据不公开。

- 如果涉及账号、数据泄露或其他安全问题，请[私下反馈](SECURITY.md)，避免在公开 Issue 中贴出敏感信息。
- 一般使用问题，请在 [Issues](https://github.com/haohanxing411-dev/haohan-showcase/issues) 中说明复现步骤、预期结果和实际结果。
- 请不要公开提交账号密码、验证码、密钥、聊天内容或其他个人信息。
- 觉得这个方向有意思，欢迎点一下右上角的 **Star**。也欢迎提出你最希望浩瀚解决的真实问题。

---

## English summary

Haohan is a personal AI agent project focused on task planning, transparent progress, and explicit user approval for actions. This public repository offers a product overview, a verified live entry, a walkthrough, and an isolated educational example. Production source, secrets, and user data remain private.

[Try Haohan](https://haohan.xiaoxing-pares.top/) · [Getting started](https://haohan.xiaoxing-pares.top/start/) · [Report feedback](https://github.com/haohanxing411-dev/haohan-showcase/issues)
