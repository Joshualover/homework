#!/usr/bin/env python3
"""
PRD文档自动生成脚本
支持创建标准的产品需求文档框架，包含完整模块结构
"""

import argparse
import os
from datetime import datetime


class PRDGenerator:
    """PRD文档生成器"""

    def __init__(self, product_name="Web应用", version="v1.0", author="产品经理"):
        self.product_name = product_name
        self.version = version
        self.author = author
        self.current_date = datetime.now().strftime("%Y-%m-%d")

    def generate_prd_header(self):
        """生成PRD文档头"""
        return f"""---
name: prd_spec
description: 产品需求文档（{self.product_name}）- {self.version}
---

# 产品需求文档：{self.product_name}

**文档版本**：{self.version}
**创建日期**：{self.current_date}
**创建人**：{self.author}
**文档状态**：草稿
**审查状态**：待评审

---

## 版本历史

| 版本 | 日期 | 修改内容 | 修改人 | 状态 |
|------|------|----------|--------|------|
| {self.version} | {self.current_date} | 初稿创建 | {self.author} | 草稿 |

---

## 1. 产品概述

### 1.1 产品背景
>**简要说明产品/功能的背景、市场机遇和目标**
>
>【在此处描述：为什么要做这个产品？它解决了什么问题？市场上存在什么样的机会？】

### 1.2 产品目标
>**明确产品的业务目标和用户目标**
>
>【业务目标示例：提升转化率20%、降低用户流失率15%、提升用户满意度至4.5分等】
>
>【用户目标示例：帮助用户快速完成XX任务、提升用户使用效率30%等】

### 1.3 核心价值主张
>**用一句话清晰表达产品为用户创造的核心价值**
>
>【示例：为忙碌的职场人士提供一个简洁高效的任务管理工具，帮助他们提升工作效率】

### 1.4 成功指标（KPI）
>**定义衡量产品成功的关键指标**
>
>- **核心指标**：DAU、MAU、转化率、留存率等
>- **功能指标**：功能使用率、任务完成率、平均使用时长等
>- **商业指标**：付费转化率、ARPU、LTV等

---

## 2. 目标用户分析

### 2.1 用户画像（Persona）

#### 2.1.1 用户画像1：【用户类型1】
- **基本信息**：年龄、性别、职业、所在城市
- **使用场景**：何时、何地、何种设备使用产品
- **核心痛点**：当前解决方案的不足
- **期望目标**：对产品的期待
- **技术熟练度**：设备偏好、应用熟悉程度

#### 2.1.2 用户画像2：【用户类型2】
- **基本信息**：年龄、性别、职业、所在城市
- **使用场景**：何时、何地、何种设备使用产品
- **核心痛点**：当前解决方案的不足
- **期望目标**：对产品的期待
- **技术熟练度**：设备偏好、应用熟悉程度

### 2.2 使用场景描述

**场景1：【场景名称】**
- **触发时机**：用户何时会触发该场景
- **使用环境**：设备、网络、地点
- **用户目标**：期望达成什么结果
- **关键流程**：描述主要操作步骤

**场景2：【场景名称】**
- **触发时机**：用户何时会触发该场景
- **使用环境**：设备、网络、地点
- **用户目标**：期望达成什么结果
- **关键流程**：描述主要操作步骤

---

## 3. 功能清单与优先级

### 3.1 功能模块划分
```mermaid
mindmap
  root(({self.product_name}))
    模块1: 用户管理
      功能1.1: 用户注册
      功能1.2: 用户登录
    模块2: 内容管理
      功能2.1: 数据查看
      功能2.2: 数据编辑
    模块3: 系统设置
      功能3.1: 个人设置
      功能3.2: 权限管理
```

### 3.2 功能详细列表

| 功能ID | 功能名称 | 功能描述 | 优先级 | 所属模块 | 预计工时 | 依赖关系 |
|--------|----------|----------|--------|----------|----------|----------|
| F-001 | 用户注册 | 支持邮箱注册功能 | P0 | 用户管理 | 3人天 | 无 |
| F-002 | 用户登录 | 支持邮箱+密码登录 | P0 | 用户管理 | 2人天 | F-001 |
| F-003 | 密码重置 | 支持邮箱找回密码 | P1 | 用户管理 | 2人天 | F-001 |
| F-004 | 信息展示 | 展示用户相关信息 | P0 | 内容管理 | 5人天 | F-002 |

**优先级说明**：
- **P0（Must Have）**：MVP核心功能，必须有
- **P1（Should Have）**：重要功能，应该有
- **P2（Could Have）**：增值功能，可以有
- **P3（Won't Have）**：暂不考虑，明确排除

### 3.3 MVP版本范围
>**说明最小可行产品（MVP）包含的功能范围**
>
>【列出P0级功能，明确MVP发布的核心功能清单】

---

## 4. 详细功能说明

### 4.1 功能F-001：用户注册

#### 4.1.1 功能概述
>**说明功能目的和用户价值**
>
>允许新用户通过邮箱注册账户，是用户进入系统的入口。

#### 4.1.2 业务流程图
```mermaid
sequenceDiagram
    participant 用户
    participant 前端页面
    participant 后端API
    participant 数据库
    participant 邮件服务

    用户->>前端页面: 访问注册页面
    用户->>前端页面: 输入注册信息
    用户->>前端页面: 提交注册表单
    前端页面->>后端API: POST /api/register
    后端API->>后端API: 验证数据格式
    后端API->>数据库: 检查邮箱是否已存在
    数据库-->>后端API: 返回检查结果
    后端API->>数据库: 创建用户记录（未激活）
    后端API->>邮件服务: 发送激活邮件
    邮件服务->>用户: 发送邮件
    后端API-->>前端页面: 返回成功响应
    前端页面->>用户: 提示"请查收邮件激活账户"
```

#### 4.1.3 界面原型与交互
> **页面路径**：/register
>
> **页面结构**：
>- 顶部：Logo和标题"创建账户"
>- 中部：注册表单（包含字段见下）
>- 底部：服务条款链接、登录入口
>
> **表单字段说明**：
>| 字段名称 | 类型 | 是否必填 | 校验规则 | 提示信息 |
>|----------|------|----------|----------|----------|
>| 邮箱 | 文本框 | 是 | 1. 格式验证 2. 唯一性检查 | 请输入有效邮箱地址 |
>| 密码 | 密码框 | 是 | 8-20位，包含字母和数字 | 密码强度：弱/中/强 |
>| 确认密码 | 密码框 | 是 | 与密码一致 | 两次密码不一致 |
>
> **交互规则**：
>1. 邮箱输入框失去焦点时，实时验证格式和唯一性
>2. 密码输入时实时显示强度提示（弱/中/强）
>3. 所有字段验证通过后，提交按钮变为可用状态
>4. 点击提交后显示加载状态，防止重复提交
>5. 注册成功后提示用户查收激活邮件

#### 4.1.4 异常流程处理
| 异常场景 | 触发条件 | 处理方案 | 提示信息 |
|----------|----------|----------|----------|
| 邮箱格式错误 | 格式不符合标准 | 前端实时校验 | "请输入正确的邮箱格式" |
| 邮箱已注册 | 邮箱在数据库中已存在 | 后端验证，返回错误 | "该邮箱已注册，请直接登录" |
| 密码不一致 | 两次输入密码不同 | 前端实时校验 | "两次输入的密码不一致" |
| 网络异常 | 接口请求失败 | 显示错误提示 | "网络异常，请稍后重试" |

#### 4.1.5 验收标准
>**使用Given-When-Then格式描述功能的验收条件**
>
>- **场景1：注册成功**
>  - Given 用户在注册页面
>  - When 输入有效信息并提交
>  - Then 系统创建未激活账户并发送激活邮件
>
>- **场景2：邮箱已注册**
>  - Given 用户输入已注册邮箱
>  - When 提交注册表单
>  - Then 系统提示邮箱已存在
>
>- **场景3：密码格式错误**
>  - Given 用户输入少于8位的密码
>  - When 提交注册表单
>  - Then 系统提示密码强度不足

### 4.2 功能F-002：用户登录

#### 4.2.1 功能概述
>允许已注册用户通过邮箱和密码登录系统。

#### 4.2.2 业务流程图
```mermaid
sequenceDiagram
    participant 用户
    participant 前端页面
    participant 后端API
    participant 数据库

    用户->>前端页面: 访问登录页面
    用户->>前端页面: 输入邮箱和密码
    用户->>前端页面: 点击登录按钮
    前端页面->>后端API: POST /api/login
    后端API->>数据库: 查询用户信息
    数据库-->>后端API: 返回用户数据
    后端API->>后端API: 验证密码
    后端API->>后端API: 生成JWT Token
    后端API-->>前端页面: 返回Token
    前端页面->>前端页面: 存储Token
    前端页面->>用户: 跳转到首页
```

#### 4.2.3 界面原型与交互
> **页面路径**：/login
>
> **表单字段**：
>- 邮箱：必填，格式验证
>- 密码：必填，密码输入框
>- 记住我：复选框（可选）
>
> **功能链接**：
>- 忘记密码：跳转到密码重置页面
>- 立即注册：跳转到注册页面

#### 4.2.4 异常流程处理
| 异常场景 | 触发条件 | 处理方案 | 提示信息 |
|----------|----------|----------|----------|
| 账户未激活 | 用户未通过邮箱验证 | 提示先激活账户 | "账户未激活，请查收邮件激活" |
| 密码错误 | 密码不匹配 | 允许5次尝试 | "邮箱或密码错误" |
| 账户不存在 | 邮箱未注册 | 提示注册 | "账户不存在，请先注册" |

#### 4.2.5 验收标准
>- Given 用户输入正确的邮箱和密码
>- When 点击登录按钮
>- Then 系统验证通过，用户进入系统
>
>- Given 用户账户未激活
>- When 尝试登录
>- Then 系统提示需要先激活账户

### 4.3 功能F-003：【功能名称】

#### 4.3.1 功能概述
>

#### 4.3.2 业务流程图
```mermaid
sequenceDiagram
    participant 角色1
    participant 角色2
    participant 系统
    participant 数据库

```

#### 4.3.3 界面原型与交互
>

#### 4.3.4 异常流程处理
>

#### 4.3.5 验收标准
>

---

## 5. 非功能性需求

### 5.1 性能需求
| 指标项 | 要求 | 说明 |
|--------|------|------|
| 页面加载时间 | ≤ 3秒 | 首次加载，3G网络环境 |
| 接口响应时间 | ≤ 200ms | 95%的请求 |
| 并发用户数 | 10,000 | 同时在线用户 |
| 系统可用性 | 99.9% | 年停机时间 < 8.76小时 |

### 5.2 安全需求
- **数据加密**：用户密码使用BCrypt算法加密存储，加盐处理
- **传输安全**：全站使用HTTPS协议
- **防XSS攻击**：对所有用户输入进行过滤和转义
- **防CSRF**：使用CSRF Token验证机制
- **会话管理**：使用JWT Token，过期时间2小时

### 5.3 浏览器兼容性
| 浏览器 | 最低版本 | 支持平台 |
|--------|----------|----------|
| Chrome | 80+ | Windows, macOS, Linux |
| Firefox | 75+ | Windows, macOS, Linux |
| Safari | 13+ | macOS, iOS |
| Edge | 80+ | Windows, macOS |

### 5.4 移动端兼容性
- **iOS**：Safari 13+，iOS 13+
- **Android**：Chrome 80+，Android 8+
- **响应式**：支持手机、平板、桌面三端自适应

### 5.5 可访问性（Accessibility）
- 遵循WCAG 2.1 AA级标准
- 支持键盘导航操作
- 兼容主流屏幕阅读器（NVDA、JAWS、VoiceOver）
- 文字与背景对比度 ≥ 4.5:1
- 所有表单元素有明确的label标签

### 5.6 SEO需求
- 支持服务端渲染（SSR）或静态生成（SSG）
- 页面Meta信息完整（title、description、keywords）
- 使用语义化HTML标签
- 支持结构化数据标记（Schema.org）
- 提供XML网站地图

---

## 6. 数据埋点需求

### 6.1 埋点原则
- 覆盖用户核心行为路径
- 关键业务节点必须有埋点
- 性能监控点（页面加载、接口响应）
- 异常情况记录（错误、异常流程）

### 6.2 事件列表

#### 6.2.1 用户行为事件
| 事件名称 | 事件代码 | 触发时机 | 事件参数 |
|----------|----------|----------|----------|
| 页面访问 | page_view | 页面加载完成 | page_url, referrer, user_id |
| 用户注册 | user_register | 注册成功 | user_id, register_type, timestamp |
| 用户登录 | user_login | 登录成功 | user_id, login_type, timestamp |
| 功能点击 | feature_click | 点击功能按钮 | feature_name, page_url, user_id |

**示例事件上报格式**：
```javascript
{
  "event": "user_register",
  "timestamp": 1680000000000,
  "user_id": "user_123456",
  "properties": {
    "register_type": "email",
    "referrer": "google"
  }
}
```

#### 6.2.2 性能监控事件
| 事件名称 | 触发时机 | 监控指标 |
|----------|----------|----------|
| page_load_time | 页面加载完成 | 加载时长、资源大小 |
| api_response_time | 接口返回 | 响应时长、状态码 |
| error_log | 前端错误 | 错误类型、错误信息 |

### 6.3 核心指标定义

#### 6.3.1 留存指标
- **次日留存率**：注册后第一天回访的用户占比
- **7日留存率**：注册后第七天回访的用户占比
- **30日留存率**：注册后第三十天回访的用户占比

#### 6.3.2 转化指标
- **注册转化率**：访问注册页 → 完成注册的转化率
- **激活转化率**：完成注册 → 激活账户的转化率
- **功能使用率**：使用某功能的用户占比

#### 6.3.3 行为指标
- **平均使用时长**：每次访问的平均停留时长
- **访问频次**：每日/每周/每月平均访问次数
- **核心功能使用频次**：关键功能的使用频率

---

## 7. 技术接口需求

### 7.1 API接口清单

#### 7.1.1 用户注册
```
POST /api/v1/users/register

Request Body:
{
  "email": "user@example.com",
  "password": "encrypted_password"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "user_id": "user_123456",
    "status": "inactive",
    "activation_token": "token_string"
  }
}
```

#### 7.1.2 用户登录
```
POST /api/v1/users/login

Request Body:
{
  "email": "user@example.com",
  "password": "encrypted_password"
}

Response:
{
  "code": 200,
  "message": "success",
  "data": {
    "user_id": "user_123456",
    "token": "jwt_token_string",
    "expire_time": 1680000000000
  }
}
```

### 7.2 第三方集成
>

---

## 8. 项目风险与应对

| 风险描述 | 风险等级 | 可能性 | 影响程度 | 应对措施 | 责任人 |
|----------|----------|--------|----------|----------|--------|
| 技术难度超出预期 | 中 | 中 | 中 | 提前技术预研，准备备选方案 | 技术负责人 |
| 需求变更频繁 | 中 | 高 | 中 | 加强需求评审，明确变更流程 | 产品经理 |
| 开发资源不足 | 低 | 中 | 高 | 提前申请资源，调整开发计划 | 项目经理 |

---

## 9. 附录

### 9.1 术语表
| 术语 | 说明 |
|------|------|
| PRD | 产品需求文档（Product Requirements Document） |
| MVP | 最小可行产品（Minimum Viable Product） |
| DAU | 日活跃用户（Daily Active User） |
| JWT | JSON Web Token，用于身份验证 |

### 9.2 参考文档
- [用户画像文档](./personas.md)
- [竞品分析报告](./competitive_analysis.md)
- [数据埋点方案](./tracking_plan.md)

### 9.3 设计稿与原型
- [线框图](./wireframes/)
- [交互原型](./prototype/)

---

**文档结束**

*本PRD文档由产品经理技能自动生成 - {self.current_date}*
"""

    def generate_user_story_template(self):
        """生成用户故事模板"""
        return f"""---
name: user_stories
---

# 用户故事清单

**产品名称**：{self.product_name}
**文档版本**：{self.version}
**创建日期**：{self.current_date}

---

## 用户故事列表

| ID | 用户故事 | 优先级 | 验收标准 | 所属模块 | 预计工时 |
|----|----------|--------|----------|----------|----------|
| US-001 | 作为【用户角色】，我希望【完成某个功能】，以便【实现价值】 | P0 | 1. Given...When...Then...<br>2. ... | 模块名称 | 3人天 |
| US-002 | 作为新用户，我希望能够通过邮箱注册账户，以便开始使用产品 | P0 | 1. 给定我在注册页面，当我输入有效信息并提交，则创建账户并发送验证邮件<br>2. 给定我输入已注册邮箱，当我提交表单，则提示邮箱已存在 | 用户管理 | 3人天 |
| US-003 | 作为已注册用户，我希望能够通过邮箱和密码登录，以便访问我的账户 | P0 | 1. 给定我输入正确的邮箱和密码，当我点击登录，则成功进入系统<br>2. 给定我账户未激活，当我尝试登录，则提示需要先激活 | 用户管理 | 2人天 |
| US-004 | 作为用户，我希望能够重置密码，以便在忘记密码时恢复账户 | P1 | 1. 给定我点击忘记密码，当我输入注册邮箱，则发送重置邮件<br>2. 给定我点击邮件链接，当我设置新密码，则更新密码并提示成功 | 用户管理 | 2人天 |

---

## 用户故事编写规范

### INVEST原则
1. **Independent（独立）**：用户故事可独立交付和验证
2. **Negotiable（可协商）**：细节可在开发过程中协商调整
3. **Valuable（有价值）**：为用户或客户提供明确价值
4. **Estimable（可估算）**：团队能够估算工作量
5. **Small（小规模）**：可在单个迭代内完成
6. **Testable（可测试）**：有明确的验收标准

### 验收标准格式
采用Given-When-Then格式：
- **Given**：前置条件（在某个状态下）
- **When**：执行动作（当执行某个操作）
- **Then**：预期结果（得到某个结果）

### 优先级说明
- **P0（Must Have）**：MVP核心功能，必须有
- **P1（Should Have）**：重要功能，应该有
- **P2（Could Have）**：增值功能，可以有
- **P3（Won't Have）**：暂不需要，明确不做

---

**文档结束**
"""

    def generate_all(self, output_dir):
        """生成所有文档"""
        # 生成PRD文档
        prd_content = self.generate_prd_header()
        prd_file = os.path.join(output_dir, f"prd_{self.product_name.replace(' ', '_').lower()}_{self.version}.md")
        with open(prd_file, 'w', encoding='utf-8') as f:
            f.write(prd_content)
        print(f"✅ PRD文档已生成：{prd_file}")

        # 生成用户故事文档
        story_content = self.generate_user_story_template()
        story_file = os.path.join(output_dir, f"user_stories_{self.product_name.replace(' ', '_').lower()}.md")
        with open(story_file, 'w', encoding='utf-8') as f:
            f.write(story_content)
        print(f"✅ 用户故事文档已生成：{story_file}")

        return prd_file, story_file


def main():
    parser = argparse.ArgumentParser(description='生成PRD文档模板')
    parser.add_argument('--product', type=str, default='Web应用', help='产品名称')
    parser.add_argument('--version', type=str, default='v1.0', help='文档版本')
    parser.add_argument('--author', type=str, default='产品经理', help='创建人')
    parser.add_argument('--output', type=str, default='./', help='输出目录')

    args = parser.parse_args()

    # 创建生成器
    generator = PRDGenerator(
        product_name=args.product,
        version=args.version,
        author=args.author
    )

    # 确保输出目录存在
    os.makedirs(args.output, exist_ok=True)

    print(f"开始生成PRD文档...")
    print(f"产品名称：{args.product}")
    print(f"文档版本：{args.version}")
    print(f"输出目录：{args.output}")
    print("=" * 50)

    # 生成文档
    prd_file, story_file = generator.generate_all(args.output)

    print("=" * 50)
    print("✨ 文档生成完成！")
    print(f"📄 PRD文档：{prd_file}")
    print(f"📄 用户故事：{story_file}")
    print("\n下一步：")
    print("1. 根据实际需求修改和完善文档内容")
    print("2. 补充具体的业务流程图和界面原型")
    print("3. 组织PRD评审会，收集反馈意见")
    print("4. 迭代更新文档版本")


if __name__ == '__main__':
    main()
