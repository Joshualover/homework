#!/usr/bin/env python3
"""
修复后的前端组件代码生成脚本
"""

import argparse
import os


class ComponentGenerator:
    """组件代码生成器"""

    def __init__(self, component_name: str, component_type: str = "presentational"):
        self.component_name = component_name
        self.component_type = component_type
        self.file_safe_name = component_name.replace(" ", "").replace("-", "").replace("_", "").capitalize()

    def generate_component_tsx(self):
        """生成React组件代码"""
        if self.component_type == "form":
            return self._generate_form_component()
        elif self.component_type == "table":
            return self._generate_table_component()
        elif self.component_type == "modal":
            return self._generate_modal_component()
        else:
            return self._generate_presentational_component()

    def _generate_presentational_component(self):
        """生成展示组件"""
        return f'''import React from 'react';
import styles from './{self.file_safe_name}.module.css';

export interface {self.file_safe_name}Props {{
  className?: string;
  style?: React.CSSProperties;
}}

export const {self.file_safe_name} = ({{
  className = '',
  style,
  ...props
}}: {self.file_safe_name}Props) => {{
  return (
    <div
      className={{{{`
        ${{styles.root}}
        ${{{{className}}}}
      `}}}}
      style={{{{style}}}}
      {{...props}}
    >
      <div className={{{{styles.content}}}}>
        {{/* 组件内容 */}}
      </div>
    </div>
  );
}};

export default {self.file_safe_name};
'''

    def _generate_form_component(self):
        """生成表单组件"""
        return f'''import React from 'react';
import {{ Form, Input, Button, Space }} from 'antd';
import type {{ FormProps }} from 'antd';
import styles from './{self.file_safe_name}.module.css';

export interface {self.file_safe_name}Props {{
  initialValues?: Record<string, any>;
  onSubmit?: (values: any) => void;
  onCancel?: () => void;
  loading?: boolean;
}}

export const {self.file_safe_name} = ({{
  initialValues,
  onSubmit,
  onCancel,
  loading = false,
}}: {self.file_safe_name}Props) => {{
  const [form] = Form.useForm();

  const handleSubmit: FormProps['onFinish'] = (values) => {{
    onSubmit?.(values);
  }};

  const handleReset = () => {{
    form.resetFields();
  }};

  return (
    <Form
      form={{form}}
      initialValues={{initialValues}}
      onFinish={{handleSubmit}}
      layout="vertical"
      className={{{{styles.form}}}}
    >
      <Form.Item
        name="name"
        label="名称"
        rules={{[[{{ required: true, message: '请输入名称' }}]]}}
      >
        <Input placeholder="请输入名称" />
      </Form.Item>

      <Form.Item
        name="description"
        label="描述"
        rules={{[[{{ required: true, message: '请输入描述' }}]]}}
      >
        <Input.TextArea placeholder="请输入描述" rows={{4}} />
      </Form.Item>

      <Form.Item>
        <Space>
          <Button type="primary" htmlType="submit" loading={{loading}}>
            提交
          </Button>
          <Button onClick={{handleReset}}>
            重置
          </Button>
          <Button onClick={{onCancel}}>
            取消
          </Button>
        </Space>
      </Form.Item>
    </Form>
  );
}};

export default {self.file_safe_name};
'''

    def _generate_table_component(self):
        """生成表格组件"""
        return f'''import React, {{ useState }} from 'react';
import {{ Table, TableProps }} from 'antd';
import type {{ ColumnsType }} from 'antd/es/table';
import styles from './{self.file_safe_name}.module.css';

export interface {self.file_safe_name}Props<T> {{
  columns: ColumnsType<T>;
  dataSource: T[];
  loading?: boolean;
  pagination?: TableProps<T>['pagination'];
  rowSelection?: TableProps<T>['rowSelection'];
  onRowClick?: (record: T) => void;
  className?: string;
}}

export const {self.file_safe_name} = <T extends object>({{
  columns,
  dataSource,
  loading = false,
  pagination,
  rowSelection,
  onRowClick,
  className = '',
}}: {self.file_safe_name}Props<T>) => {{
  const [selectedRowKeys, setSelectedRowKeys] = useState<React.Key[]>([]);

  const handleRowClick = (record: T) => ({{
    onClick: () => {{
      onRowClick?.(record);
    }},
  }});

  const tableRowSelection = rowSelection ? {{
    ...rowSelection,
    selectedRowKeys,
    onChange: (newSelectedRowKeys: React.Key[]) => {{
      setSelectedRowKeys(newSelectedRowKeys);
      rowSelection.onChange?.(newSelectedRowKeys, []);
    }},
  }} : undefined;

  return (
    <Table
      rowKey="id"
      columns={{columns}}
      dataSource={{dataSource}}
      loading={{loading}}
      pagination={{pagination}}
      rowSelection={{tableRowSelection}}
      onRow={{handleRowClick}}
      className={{{{`
        ${{styles.table}}
        ${{{{className}}}}
      `}}}}
      scroll={{ x: 'max-content' }}
    />
  );
}};

export default {self.file_safe_name};
'''

    def _generate_modal_component(self):
        """生成模态框组件"""
        return f'''import React from 'react';
import {{ Modal as AntModal, ModalProps }} from 'antd';
import styles from './{self.file_safe_name}.module.css';

export interface {self.file_safe_name}Props extends ModalProps {{
  title: string;
  children: React.ReactNode;
  onOk?: () => void;
  onCancel?: () => void;
  okText?: string;
  cancelText?: string;
  confirmLoading?: boolean;
}}

export const {self.file_safe_name} = ({{
  title,
  children,
  onOk,
  onCancel,
  okText = '确定',
  cancelText = '取消',
  confirmLoading = false,
  ...modalProps
}}: {self.file_safe_name}Props) => {{
  return (
    <AntModal
      title={{title}}
      onOk={{onOk}}
      onCancel={{onCancel}}
      okText={{okText}}
      cancelText={{cancelText}}
      confirmLoading={{confirmLoading}}
      className={{{{styles.modal}}}}
      centered
      {{...modalProps}}
    >
      <div className={{{{styles.content}}}}>
        {{children}}
      </div>
    </AntModal>
  );
}};

export default {self.file_safe_name};
'''

    def generate_css(self):
        """生成CSS样式"""
        return f'''.root {{
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
}}

.content {{
  flex: 1;
  padding: 16px;
}}

/* 自定义样式 */
.custom-class {{
  background: var(--color-bg-container);
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}}
'''

    def generate_test(self):
        """生成测试文件"""
        return f'''import {{
  describe,
  it,
  expect,
  vi,
  beforeEach,
}} from 'vitest';
import {{ render, screen, fireEvent }} from '@testing-library/react';
import {{ {self.file_safe_name} }} from './{self.file_safe_name}';

describe('{self.file_safe_name}', () => {{
  describe('Render', () => {{
    it('should render component', () => {{
      render(
        <{self.file_safe_name} />
      );
      expect(screen.getByRole('div')).toBeInTheDocument();
    }});

    it('should render with custom className', () => {{
      const {{ container }} = render(
        <{self.file_safe_name} className="custom-class" />
      );
      expect(container.firstChild).toHaveClass('custom-class');
    }});

    it('should render with custom style', () => {{
      const {{ container }} = render(
        <{self.file_safe_name} style={{ color: 'red' }} />
      );
      expect(container.firstChild).toHaveStyle({{ color: 'red' }});
    }});
  }});

  describe('Interaction', () => {{
    it('should handle click events', () => {{
      const onClick = vi.fn();
      render(
        <{self.file_safe_name} onClick={{onClick}} />
      );
      fireEvent.click(screen.getByRole('div'));
      expect(onClick).toHaveBeenCalledTimes(1);
    }});
  }});

  describe('Accessibility', () => {{
    it('should be accessible', () => {{
      const {{ container }} = render(
        <{self.file_safe_name} aria-label="test component" />
      );
      expect(screen.getByLabelText('test component')).toBeInTheDocument();
    }});
  }});
}});
'''

    def generate_index(self):
        """生成导出文件"""
        return f'''export {{{self.file_safe_name}, type {self.file_safe_name}Props}} from './{self.file_safe_name}';
export {{{self.file_safe_name} as default}} from './{self.file_safe_name}';
'''

    def generate_documents(self):
        """生成组件文档"""
        default_props = ""
        default_events = ""

        if self.component_type == "form":
            default_props = """| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| initialValues | 初始值 | `Record<string, any>` | - |
| onSubmit | 提交回调 | `(values) => void` | - |
| onCancel | 取消回调 | `() => void` | - |
| loading | 加载状态 | `boolean` | `false` |"""
            default_events = """| 事件名称 | 说明 | 回调参数 |
|----------|------|----------|
| onSubmit | 表单提交 | `values: any` |
| onCancel | 取消操作 | `-` |"""

        elif self.component_type == "table":
            default_props = """| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| columns | 列定义 | `ColumnsType<T>` | - |
| dataSource | 数据源 | `T[]` | - |
| loading | 加载状态 | `boolean` | `false` |
| pagination | 分页配置 | `TableProps<T>['pagination']` | - |
| rowSelection | 行选择 | `TableProps<T>['rowSelection']` | - |
| onRowClick | 行点击 | `(record: T) => void` | - |"""
            default_events = """| 事件名称 | 说明 | 回调参数 |
|----------|------|----------|
| onRowClick | 行点击 | `record: T` |"""

        elif self.component_type == "modal":
            default_props = """| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| title | 标题 | `string` | - |
| children | 内容 | `React.ReactNode` | - |
| onOk | 确定回调 | `() => void` | - |
| onCancel | 取消回调 | `() => void` | - |
| confirmLoading | 确认加载 | `boolean` | `false` |
| okText | 确定按钮文字 | `string` | `'确定'` |
| cancelText | 取消按钮文字 | `string` | `'取消'` |"""
            default_events = """| 事件名称 | 说明 | 回调参数 |
|----------|------|----------|
| onOk | 点击确定 | `-` |
| onCancel | 点击取消 | `-` |"""

        else:
            default_props = """| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| className | 自定义类名 | `string` | `''` |
| style | 内联样式 | `React.CSSProperties` | - |
| ...props | 其他属性 | `any` | - |"""
            default_events = "| - | - | - |"

        return f'''# {self.component_name} 组件

## 概述

{self.component_name} 是一个{self.component_type}组件，用于...

## API

### Props

{default_props}

### Events

{default_events}

## 使用示例

### 基础用法

```tsx
import {{{self.file_safe_name}}} from './{self.file_safe_name}';

const App = () => (
  <{self.file_safe_name} />
);
```

### 自定义样式

```tsx
<{self.file_safe_name}
  className="custom-class"
  style={{ color: 'red' }}
/>
```

## 注意事项

1. 组件支持所有HTML原生属性
'''

    def generate_all(self, output_dir: str):
        """生成所有文件"""
        component_dir = os.path.join(output_dir, self.file_safe_name)
        os.makedirs(component_dir, exist_ok=True)

        # 生成组件文件
        with open(
            os.path.join(component_dir, f"{self.file_safe_name}.tsx"), "w", encoding="utf-8"
        ) as f:
            f.write(self.generate_component_tsx())

        # 生成样式文件
        with open(
            os.path.join(component_dir, f"{self.file_safe_name}.module.css"), "w", encoding="utf-8"
        ) as f:
            f.write(self.generate_css())

        # 生成测试文件
        with open(
            os.path.join(component_dir, f"{self.file_safe_name}.test.tsx"), "w", encoding="utf-8"
        ) as f:
            f.write(self.generate_test())

        # 生成导出文件
        with open(os.path.join(component_dir, "index.ts"), "w", encoding="utf-8") as f:
            f.write(self.generate_index())

        # 生成文档
        with open(
            os.path.join(component_dir, f"{self.file_safe_name}.md"), "w", encoding="utf-8"
        ) as f:
            f.write(self.generate_documents())

        print(f"组件 {self.component_name} 创建成功!")
        print(f"目录: {component_dir}")
        print("\n生成文件:")
        print(f"  - {self.file_safe_name}/{self.file_safe_name}.tsx")
        print(f"  - {self.file_safe_name}/{self.file_safe_name}.module.css")
        print(f"  - {self.file_safe_name}/{self.file_safe_name}.test.tsx")
        print(f"  - {self.file_safe_name}/index.ts")
        print(f"  - {self.file_safe_name}/{self.file_safe_name}.md")


def main():
    parser = argparse.ArgumentParser(description='生成前端组件代码')
    parser.add_argument('--name', type=str, required=True, help='组件名称')
    parser.add_argument(
        '--type',
        type=str,
        choices=['presentational', 'form', 'table', 'modal'],
        default='presentational',
        help='组件类型',
    )
    parser.add_argument('--output', type=str, default='./', help='输出目录')

    args = parser.parse_args()

    print("=" * 50)
    print("前端组件代码生成器")
    print("=" * 50)
    print(f"组件名称: {args.name}")
    print(f"组件类型: {args.type}")
    print(f"输出目录: {args.output}")
    print("=" * 50)

    generator = ComponentGenerator(
        component_name=args.name, component_type=args.type
    )

    generator.generate_all(args.output)

    print("\n组件生成完成！")
    print("\n下一步: 将生成的组件导入到你的项目中:")
    print(f"\n  import {{ {generator.file_safe_name} }} from './{generator.file_safe_name}';")
    print("\n  <App>")
    print(f"    <{{generator.file_safe_name}} />")
    print("  </App>")


if __name__ == "__main__":
    main()
