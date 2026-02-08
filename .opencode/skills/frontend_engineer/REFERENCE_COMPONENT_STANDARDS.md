# 前端组件开发规范

## 一、组件设计原则

### 1.1 组件分类

**基础组件（Presentational Components）**
- 只负责UI展示
- 接收props，渲染UI
- 无状态或只有局部UI状态
- 不直接操作数据
- 可复用性强，位于`components/common/`

示例：Button、Input、Modal、Card、Table

**业务组件（Container Components）**
- 负责业务逻辑
- 管理状态，调用API
- 组合基础组件
- 包含业务流程
- 可复用性中等，位于`components/business/`

示例：UserForm（组合Input/Button）、UserTable（组合Table/Pagination）

**页面组件（Page Components）**
- 对应路由页面
- 组合业务组件和基础组件
- 处理页面生命周期
- 不可复用，位于`pages/`

示例：LoginPage、DashboardPage、UserListPage

### 1.2 组件设计原则

**单一职责原则**
- 一个组件只做一件事
- 组件逻辑复杂时考虑拆分
- 避免臃肿的"上帝组件"

**开闭原则**
- 对扩展开放（通过props）
- 对修改关闭（不修改内部逻辑）

**接口隔离原则**
- 只暴露必要的props
- 不强制组件使用不需要的功能

**组合优于继承**
- 使用props.children组合组件
- 使用Hook组合逻辑
- 避免组件继承

## 二、组件开发规范

### 2.1 组件文件结构

```
components/
└── Button/
    ├── Button.tsx           # 组件实现（必需）
    ├── Button.module.css    # 组件样式（必需）
    ├── Button.test.tsx      # 组件测试（必需）
    ├── Button.stories.tsx   # Storybook文档（推荐）
    ├── types.ts             # 类型定义（可选）
    └── index.ts             # 导出文件（必需）
```

**组件实现（Button.tsx）**
```typescript
import { ButtonHTMLAttributes, ReactNode } from 'react';
import styles from './Button.module.css';

// 1. 定义Props接口
export interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  children: ReactNode;
  variant?: 'primary' | 'secondary' | 'text' | 'danger' | 'ghost';
  size?: 'small' | 'medium' | 'large';
  loading?: boolean;
  fullWidth?: boolean;
  icon?: ReactNode;
  iconPosition?: 'left' | 'right';
}

// 2. 主组件实现
export const Button = ({
  children,
  variant = 'primary',
  size = 'medium',
  loading = false,
  fullWidth = false,
  icon,
  iconPosition = 'left',
  disabled,
  className = '',
  onClick,
  type = 'button',
  ...props
}: ButtonProps) => {
  // 3. 类名组合
  const buttonClasses = [
    styles.button,
    styles[`button--${variant}`],
    styles[`button--${size}`],
    fullWidth && styles['button--full-width'],
    icon && styles['button--with-icon'],
    className,
  ].filter(Boolean).join(' ');

  // 4. 事件处理
  const handleClick = (event: React.MouseEvent<HTMLButtonElement>) => {
    if (loading || disabled) {
      event.preventDefault();
      return;
    }
    onClick?.(event);
  };

  // 5. 渲染
  return (
    <button
      className={buttonClasses}
      disabled={disabled || loading}
      onClick={handleClick}
      type={type}
      {...props}
    >
      {loading && <span className={styles.spinner} />}

      {!loading && icon && iconPosition === 'left' && (
        <span className={styles['button-icon']}>
          {icon}
        </span>
      )}

      <span className={styles['button-content']}>
        {children}
      </span>

      {!loading && icon && iconPosition === 'right' && (
        <span className={styles['button-icon']}>
          {icon}
        </span>
      )}
    </button>
  );
};

// 6. 默认导出
export default Button;
```

**CSS Modules（Button.module.css）**
```css
/* 基础样式 */
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--space-2);
  padding: var(--space-3) var(--space-5);
  font-size: var(--font-size-md);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-normal);
  border: 1px solid transparent;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: all 0.2s ease;
  user-select: none;
  white-space: nowrap;
  outline: none;
  position: relative;
  overflow: hidden;
}

/* 禁用状态 */
.button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  pointer-events: none;
}

/* 加载状态 */
.button:disabled:not(.button--loading) {
  opacity: 0.6;
}

/* 尺寸变体 */
.button--small {
  padding: var(--space-2) var(--space-4);
  font-size: var(--font-size-sm);
  border-radius: var(--radius-sm);
}

.button--medium {
  padding: var(--space-3) var(--space-5);
  font-size: var(--font-size-md);
}

.button--large {
  padding: var(--space-4) var(--space-6);
  font-size: var(--font-size-lg);
  border-radius: var(--radius-lg);
}

.button--full-width {
  width: 100%;
  display: flex;
}

/* 主题变体 */
.button--primary {
  background-color: var(--color-primary-500);
  color: var(--color-white);
  border-color: var(--color-primary-500);
}

.button--primary:hover:not(:disabled) {
  background-color: var(--color-primary-600);
  border-color: var(--color-primary-600);
}

.button--primary:active:not(:disabled) {
  background-color: var(--color-primary-700);
  border-color: var(--color-primary-700);
}

.button--secondary {
  background-color: transparent;
  color: var(--color-primary-500);
  border-color: var(--color-neutral-300);
}

.button--secondary:hover:not(:disabled) {
  background-color: var(--color-neutral-50);
  border-color: var(--color-neutral-400);
}

.button--text {
  background-color: transparent;
  color: var(--color-primary-500);
  border-color: transparent;
  text-decoration: underline;
}

.button--text:hover:not(:disabled) {
  background-color: var(--color-neutral-50);
}

.button--danger {
  background-color: var(--color-error);
  color: var(--color-white);
  border-color: var(--color-error);
}

.button--danger:hover:not(:disabled) {
  background-color: var(--color-error-dark);
  border-color: var(--color-error-dark);
}

.button--ghost {
  background-color: rgba(255, 255, 255, 0.9);
  color: var(--color-primary-500);
  border-color: var(--color-primary-500);
  backdrop-filter: blur(4px);
}

/* 图标支持 */
.button--with-icon {
  /* 图标和内边距调整 */
}

.button-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  width: 1em;
  height: 1em;
  font-size: 1.2em;
}

.button-icon:first-child {
  margin-left: -0.25em;
}

.button-icon:last-child {
  margin-right: -0.25em;
}

/* 加载动画 */
.button--loading {
  cursor: not-allowed;
  pointer-events: none;
}

.spinner {
  display: inline-block;
  width: 1em;
  height: 1em;
  border: 2px solid currentColor;
  border-top-color: transparent;
  border-radius: 50%;
  animation: button-spin 1s linear infinite;
}

@keyframes button-spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}

/* 次要内容透明度 */
.button--loading .button-content,
.button--loading .button-icon {
  opacity: 0;
}

/* 焦点状态 */
.button:focus-visible {
  outline: 2px solid var(--color-primary-400);
  outline-offset: 2px;
}
```

**测试文件（Button.test.tsx）**
```typescript
import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from './Button';

describe('Button Component', () => {
  describe('Render', () => {
    it('should render button with text', () => {
      render(<Button>Click Me</Button>);
      expect(screen.getByText('Click Me')).toBeInTheDocument();
    });

    it('should render button with default variant (primary)', () => {
      const { container } = render(<Button>Primary</Button>);
      expect(container.firstChild).toHaveClass('button--primary');
    });

    it('should render button with custom className', () => {
      const { container } = render(<Button className="custom-class">Test</Button>);
      expect(container.firstChild).toHaveClass('custom-class');
    });
  });

  describe('Variants', () => {
    it('should render secondary variant', () => {
      const { container } = render(<Button variant="secondary">Secondary</Button>);
      expect(container.firstChild).toHaveClass('button--secondary');
    });

    it('should render text variant', () => {
      const { container } = render(<Button variant="text">Text Button</Button>);
      expect(container.firstChild).toHaveClass('button--text');
    });

    it('should render danger variant', () => {
      const { container } = render(<Button variant="danger">Danger</Button>);
      expect(container.firstChild).toHaveClass('button--danger');
    });

    it('should render ghost variant', () => {
      const { container } = render(<Button variant="ghost">Ghost</Button>);
      expect(container.firstChild).toHaveClass('button--ghost');
    });
  });

  describe('Sizes', () => {
    it('should render small size', () => {
      const { container } = render(<Button size="small">Small</Button>);
      expect(container.firstChild).toHaveClass('button--small');
    });

    it('should render medium size (default)', () => {
      const { container } = render(<Button size="medium">Medium</Button>);
      expect(container.firstChild).toHaveClass('button--medium');
    });

    it('should render large size', () => {
      const { container } = render(<Button size="large">Large</Button>);
      expect(container.firstChild).toHaveClass('button--large');
    });
  });

  describe('States', () => {
    it('should disable button', () => {
      const { container } = render(<Button disabled>Disabled</Button>);
      expect(container.firstChild).toBeDisabled();
    });

    it('should show loading state', () => {
      const { container } = render(<Button loading>Loading</Button>);
      expect(container.firstChild).toBeDisabled();
      expect(container.querySelector('.spinner')).toBeInTheDocument();
    });

    it('should hide content when loading', () => {
      render(<Button loading>Content</Button>);
      const content = screen.queryByText('Content');
      expect(content).toHaveClass('button-content');
      expect(content).toHaveStyle({ opacity: 0 });
    });
  });

  describe('Full Width', () => {
    it('should render full width button', () => {
      const { container } = render(<Button fullWidth>Full Width</Button>);
      expect(container.firstChild).toHaveClass('button--full-width');
    });
  });

  describe('Icons', () => {
    it('should render button with left icon', () => {
      const icon = <span data-testid="icon">🔍</span>;
      const { container } = render(<Button icon={icon} iconPosition="left">Search</Button>);
      expect(screen.getByTestId('icon')).toBeInTheDocument();
      expect(container.firstChild).toHaveClass('button--with-icon');
    });

    it('should render button with right icon', () => {
      const icon = <span data-testid="icon">→</span>;
      const { container } = render(<Button icon={icon} iconPosition="right">Next</Button>);
      expect(screen.getByTestId('icon')).toBeInTheDocument();
    });
  });

  describe('Events', () => {
    it('should call onClick when clicked', () => {
      const handleClick = vi.fn();
      render(<Button onClick={handleClick}>Click</Button>);

      const button = screen.getByRole('button');
      fireEvent.click(button);

      expect(handleClick).toHaveBeenCalledTimes(1);
    });

    it('should not call onClick when disabled', () => {
      const handleClick = vi.fn();
      render(<Button onClick={handleClick} disabled>Click</Button>);

      const button = screen.getByRole('button');
      fireEvent.click(button);

      expect(handleClick).not.toHaveBeenCalled();
    });

    it('should not call onClick when loading', () => {
      const handleClick = vi.fn();
      render(<Button onClick={handleClick} loading>Click</Button>);

      const button = screen.getByRole('button');
      fireEvent.click(button);

      expect(handleClick).not.toHaveBeenCalled();
    });
  });

  describe('Types', () => {
    it('should render button type="button" (default)', () => {
      const { container } = render(<Button>Button</Button>);
      expect(container.firstChild).toHaveAttribute('type', 'button');
    });

    it('should render button type="submit"', () => {
      const { container } = render(<Button type="submit">Submit</Button>);
      expect(container.firstChild).toHaveAttribute('type', 'submit');
    });

    it('should render button type="reset"', () => {
      const { container } = render(<Button type="reset">Reset</Button>);
      expect(container.firstChild).toHaveAttribute('type', 'reset');
    });
  });

  describe('Accessibility', () => {
    it('should have proper ARIA role', () => {
      render(<Button>Accessible</Button>);
      expect(screen.getByRole('button')).toBeInTheDocument();
    });

    it('should support aria-label', () => {
      render(<Button aria-label="Close dialog">X</Button>);
      expect(screen.getByLabelText('Close dialog')).toBeInTheDocument();
    });

    it('should show focus outline on keyboard navigation', () => {
      const { container } = render(<Button>Focusable</Button>);
      const button = container.firstChild as HTMLElement;

      button.focus();
      expect(button).toHaveStyle({ outline: expect.any(String) });
    });
  });

  describe('Snapshot', () => {
    it('should match snapshot', () => {
      const { asFragment } = render(
        <Button variant="primary" size="medium">
          Snapshot Test
        </Button>
      );
      expect(asFragment()).toMatchSnapshot();
    });
  });
});
```

**类型定义（types.ts）**
```typescript
export interface ButtonProps
  extends Omit<React.ButtonHTMLAttributes<HTMLButtonElement>, 'type'> {
  children: React.ReactNode;
  variant?: 'primary' | 'secondary' | 'text' | 'danger' | 'ghost';
  size?: 'small' | 'medium' | 'large';
  loading?: boolean;
  fullWidth?: boolean;
  icon?: React.ReactNode;
  iconPosition?: 'left' | 'right';
}

export type ButtonVariant = ButtonProps['variant'];
export type ButtonSize = ButtonProps['size'];
```

**导出文件（index.ts）**
```typescript
// 导出组件
export { Button, type ButtonProps } from './Button';

// 默认导出
export { Button as default } from './Button';
```

### 2.2 输入框组件（Input）

**功能要求**
- 支持多种类型（text、email、password、number、tel、url）
- 支持前缀/后缀图标
- 支持验证状态和错误提示
- 支持清除按钮（clearable）
- 支持密码可见性切换
- 支持字数限制（maxLength和showCount）
- 支持前缀/后缀文本
- 支持自动完成（autoComplete）

**Props接口**
```typescript
export interface InputProps
  extends Omit<React.InputHTMLAttributes<HTMLInputElement>, 'type'> {
  type?: 'text' | 'email' | 'password' | 'number' | 'tel' | 'url';
  label?: string;
  helperText?: string;
  error?: boolean;
  errorText?: string;
  success?: boolean;
  successText?: string;
  prefix?: React.ReactNode;
  suffix?: React.ReactNode;
  clearable?: boolean;
  onClear?: () => void;
  showPasswordToggle?: boolean;
  addonBefore?: string;
  addonAfter?: string;
  maxLength?: number;
  showCount?: boolean;
}
```

**内部状态**
```typescript
const [focused, setFocused] = useState(false);
const [showPassword, setShowPassword] = useState(false);
const [currentType, setCurrentType] = useState(type);

useEffect(() => {
  if (type === 'password' && showPasswordToggle) {
    setCurrentType(showPassword ? 'text' : 'password');
  } else {
    setCurrentType(type);
  }
}, [type, showPassword]);
```

**事件处理**
```typescript
const handleFocus = (e: React.FocusEvent<HTMLInputElement>) => {
  setFocused(true);
  onFocus?.(e);
};

const handleBlur = (e: React.FocusEvent<HTMLInputElement>) => {
  setFocused(false);
  onBlur?.(e);
};

const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
  onChange?.(e);
};

const handleClear = () => {
  if (onClear) {
    onClear();
  } else if (onChange) {
    const event = {
      target: { value: '' },
    } as React.ChangeEvent<HTMLInputElement>;
    onChange(event);
  }
};
```

**表单字段组合**
```typescript
// 表单字段包装组件
export const FormField = ({
  label,
  error,
  errorText,
  helperText,
  required,
  children,
}: FormFieldProps) => {
  return (
    <div className={styles['form-field']}>
      {label && (
        <label className={styles['form-field__label']}>
          {label}
          {required && <span className={styles['form-field__required']}>*</span>}
        </label>
      )}

      <div className={styles['form-field__control']}>
        {children}

        {helperText && !error && (
          <div className={styles['form-field__helper']}>
            {helperText}
          </div>
        )}

        {error && errorText && (
          <div className={styles['form-field__error']}>
            {errorText}
          </div>
        )}

        {success && successText && (
          <div className={styles['form-field__success']}>
            {successText}
          </div>
        )}
      </div>
    </div>
  );
};
```

### 2.3 表格组件（Table）

**功能要求**
- 列定义（columns配置）
- 数据展示（dataSource）
- 行选择（checkbox，单选/多选）
- 排序（sortable）
- 筛选（filters）
- 分页（pagination）
- 行展开（expandable）
- 单元格编辑（editable）
- 固定列（fixed）
- 加载状态（loading）
- 空数据状态（empty）

**列定义接口**
```typescript
export interface TableColumn<T = any> {
  key: string;
  dataIndex?: string;
  title: React.ReactNode;
  width?: number | string;
  minWidth?: number;
  maxWidth?: number;
  fixed?: 'left' | 'right';
  align?: 'left' | 'center' | 'right';
  sortable?: boolean;
  sorter?: (a: T, b: T) => number;
  filters?: { text: string; value: any }[];
  onFilter?: (value: any, record: T) => boolean;
  defaultFilteredValue?: any[];
  render?: (value: any, record: T, index: number) => React.ReactNode;
  className?: string;
  ellipsis?: boolean;
  resizable?: boolean;
}

export interface TableProps<T = any> {
  columns: TableColumn<T>[];
  dataSource: T[];
  loading?: boolean;
  pagination?: PaginationConfig | false;
  rowSelection?: 'checkbox' | 'radio';
  selectedRowKeys?: string[] | number[];
  onSelectionChange?: (selectedKeys: string[] | number[], selectedRows: T[]) => void;
  onRowClick?: (record: T, index: number) => void;
  onSort?: (column: TableColumn<T>, order: 'ascend' | 'descend') => void;
  onFilter?: (filters: Record<string, any[]>) => void;
  expandable?: {
    expandedRowRender: (record: T) => React.ReactNode;
    rowExpandable?: (record: T) => boolean;
  };
  emptyText?: React.ReactNode;
  className?: string;
  rowKey?: string | ((record: T) => string);
}
```

**分页配置**
```typescript
export interface PaginationConfig {
  current: number;
  pageSize: number;
  total: number;
  showSizeChanger?: boolean;
  pageSizeOptions?: string[];
  showQuickJumper?: boolean;
  showTotal?: (total: number, range: [number, number]) => React.ReactNode;
  onChange?: (page: number, pageSize: number) => void;
  onShowSizeChange?: (current: number, size: number) => void;
}
```

**排序实现**
```typescript
const [sortColumn, setSortColumn] = useState<string | null>(null);
const [sortOrder, setSortOrder] = useState<'ascend' | 'descend' | null>(null);

const handleSort = (column: TableColumn) => {
  if (!column.sortable) return;

  if (sortColumn === column.key) {
    // 切换排序顺序
    const order = sortOrder === 'ascend' ? 'descend' :
                  sortOrder === 'descend' ? null : 'ascend';
    setSortOrder(order);
    if (order === null) {
      setSortColumn(null);
    }
  } else {
    // 新列排序
    setSortColumn(column.key);
    setSortOrder('ascend');
  }

  onSort?.(column, sortOrder);
};

// 排序后的数据
const sortedData = useMemo(() => {
  if (!sortOrder || !sortColumn) {
    return dataSource;
  }

  const column = columns.find(col => col.key === sortColumn);
  if (!column || !column.sorter) {
    return dataSource;
  }

  return [...dataSource].sort(column.sorter);
}, [dataSource, sortColumn, sortOrder]);
```

**表格渲染**
```typescript
// 行渲染
const renderRow = (record: T, rowIndex: number, level = 0) => {
  const rowKey = typeof rowKeyProp === 'function'
    ? rowKeyProp(record)
    : (record as any)[rowKeyProp || 'key'] || rowIndex;

  const isSelected = selectedKeys.includes(rowKey);
  const isExpanded = expandedKeys.includes(rowKey);

  return (
    <React.Fragment key={rowKey}>
      <tr
        className={classNames(
          styles['table-row'],
          onRowClick && styles['table-row--clickable'],
          isSelected && styles['table-row--selected']
        )}
        onClick={() => handleRowClick(record, rowIndex)}
      >
        {/* 选择列 */}
        {rowSelection && (
          <td className={styles['table-cell']}>
            <input
              type={rowSelection}
              checked={isSelected}
              onChange={(e) => {
                e.stopPropagation();
                handleSelectRow(rowKey, record, e.target.checked);
              }}
            />
          </td>
        )}

        {/* 数据列 */}
        {columns.map((column, colIndex) => {
          const value = column.dataIndex
            ? (record as any)[column.dataIndex]
            : undefined;

          const content = column.render
            ? column.render(value, record, rowIndex)
            : value;

          return (
            <td
              key={`${rowKey}-${column.key}`}
              className={classNames(
                styles['table-cell'],
                column.className,
                column.ellipsis && styles['table-cell--ellipsis']
              )}
              style={{
                width: column.width,
                minWidth: column.minWidth,
                maxWidth: column.maxWidth,
                textAlign: column.align,
              }}
            >
              {content}
            </td>
          );
        })}
      </tr>

      {/* 展开行 */}
      {expandable && isExpanded && (
        <tr className={styles['table-expanded-row']}>
          <td colSpan={columns.length + (rowSelection ? 1 : 0)}>
            {expandable.expandedRowRender(record)}
          </td>
        </tr>
      )}

      {/* 子行（树形数据） */}
      {(record as any).children && (record as any).children.length > 0 && (
        (record as any).children.map((child, index) =>
          renderRow(child, index, level + 1)
        )
      )}
    </React.Fragment>
  );
};
```

**虚拟滚动优化**
```typescript
import { FixedSizeList as List } from 'react-window';

const VirtualTable = ({
  columns,
  dataSource,
  height,
  rowHeight = 48,
}: VirtualTableProps) => {
  const Row = ({ index, style }: { index: number; style: CSSProperties }) => {
    const record = dataSource[index];

    return (
      <div style={style} className={styles['virtual-row']}>
        {columns.map((column) => {
          const value = column.dataIndex
            ? (record as any)[column.dataIndex]
            : undefined;
          const content = column.render
            ? column.render(value, record, index)
            : value;

          return (
            <div
              key={column.key}
              className={styles['virtual-cell']}
              style={{
                width: column.width,
                minWidth: column.minWidth,
                maxWidth: column.maxWidth,
              }}
            >
              {content}
            </div>
          );
        })}
      </div>
    );
  };

  return (
    <List
      height={height}
      itemCount={dataSource.length}
      itemSize={rowHeight}
      width="100%"
    >
      {Row}
    </List>
  );
};
```

**表格分页**
```typescript
// 客户端分页
const [currentPage, setCurrentPage] = useState(1);
const pageSize = pagination?.pageSize || 20;

const paginatedData = useMemo(() => {
  if (pagination === false) {
    return sortedData;
  }

  const start = (currentPage - 1) * pageSize;
  const end = start + pageSize;

  return sortedData.slice(start, end);
}, [sortedData, currentPage, pageSize, pagination]);

// 服务端分页
const handlePageChange = (page: number, newPageSize?: number) => {
  if (pagination?.onChange) {
    pagination.onChange(page, newPageSize || pageSize);
  } else {
    setCurrentPage(page);
  }
};
```

### 2.4 模态框组件（Modal）

**功能要求**
- 遮罩层（backdrop）
- 居中显示
- 可关闭（ESC键、点击遮罩、关闭按钮）
- 动画效果（淡入+缩放）
- 支持内容（header、body、footer）
- 按钮配置（确认、取消、自定义）
- 禁用按钮（confirmLoading）
- 键盘导航（focus trap）
- ARIA属性

**Props接口**
```typescript
export interface ModalProps {
  visible: boolean;
  title?: React.ReactNode;
  children: React.ReactNode;
  footer?: React.ReactNode | null;
  onCancel?: () => void;
  onOk?: () => void;
  okText?: string;
  cancelText?: string;
  confirmLoading?: boolean;
  closable?: boolean;
  maskClosable?: boolean;
  keyboard?: boolean; // ESC关闭
  width?: number | string;
  className?: string;
  centered?: boolean;
  destroyOnClose?: boolean;
  afterClose?: () => void;
}
```

**动画实现**
```typescript
import { CSSTransition } from 'react-transition-group';

const Modal = ({
  visible,
  onCancel,
  children,
  ...props
}: ModalProps) => {
  return (
    <CSSTransition
      in={visible}
      timeout={300}
      classNames="modal"
      unmountOnExit
      appear
    >
      <div className={styles.modal}>
        {/* 遮罩层 */}
        <div
          className={styles['modal-mask']}
          onClick={maskClosable ? onCancel : undefined}
        />

        {/* 内容 */}
        <div
          className={classNames(
            styles['modal-wrap'],
            centered && styles['modal-wrap--centered']
          )}
          onClick={(e) => {
            if (e.target === e.currentTarget && maskClosable) {
              onCancel?.();
            }
          }}
        >
          <div className={styles['modal-content']} style={{ width }}>
            {/* Header */}
            <div className={styles['modal-header']}>
              <div className={styles['modal-title']}>
                {title}
              </div>
              {closable && (
                <button
                  className={styles['modal-close']}
                  onClick={onCancel}
                  aria-label="Close"
                >
                  ✕
                </button>
              )}
            </div>

            {/* Body */}
            <div className={styles['modal-body']}>
              {children}
            </div>

            {/* Footer */}
            <div className={styles['modal-footer']}>
              {footer !== null && (
                footer !== undefined ? footer : (
                  <>
                    <Button onClick={onCancel}>
                      {cancelText || '取消'}
                    </Button>
                    <Button
                      variant="primary"
                      onClick={onOk}
                      loading={confirmLoading}
                    >
                      {okText || '确定'}
                    </Button>
                  </>
                )
              )}
            </div>
          </div>
        </div>
      </div>
    </CSSTransition>
  );
};
```

**默认导出**
```typescript
// 命令式调用
Modal.confirm = (config: ModalFuncProps) => {
  const { title, content, onOk, onCancel, ...rest } = config;
  const div = document.createElement('div');
  document.body.appendChild(div);

  const handleClose = () => {
    ReactDOM.unmountComponentAtNode(div);
    document.body.removeChild(div);
  };

  const handleOk = async () => {
    try {
      await onOk?.();
      handleClose();
    } catch (error) {
      console.error('Modal onOk error:', error);
    }
  };

  const handleCancel = () => {
    onCancel?.();
    handleClose();
  };

  ReactDOM.render(
    <Modal
      visible={true}
      title={title}
      onOk={handleOk}
      onCancel={handleCancel}
      {...rest}
      afterClose={handleClose}
    >
      {content}
    </Modal>,
    div
  );
};
```

## 三、组件文档

### 3.1 组件文档模板

```markdown
# [组件名称] 组件文档

## 概述

[组件功能描述和使用场景]

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| [prop] | [说明] | [类型] | [默认值] |

### Events

| 事件名称 | 说明 | 回调参数 |
|----------|------|----------|
| [event] | [说明] | [参数] |

### Slots

| 名称 | 说明 |
|------|------|
| [slot] | [说明] |

## 使用示例

### 基础用法

```tsx
<[Component] [prop]="value" />
```

### 高级用法

```tsx
<[Component]>
  [内容]
</[Component]>
```

## 设计说明

[组件实现细节和设计决策]
```

### 3.2 Button组件文档示例

```markdown
# Button 按钮组件

## 概述

用于触发操作或事件的按钮组件，支持多种样式变体和状态。

## API

### Props

| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| variant | 按钮变体 | 'primary' \| 'secondary' \| 'text' \| 'danger' \| 'ghost' | 'primary' |
| size | 按钮尺寸 | 'small' \| 'medium' \| 'large' | 'medium' |
| loading | 加载状态 | boolean | false |
| disabled | 禁用状态 | boolean | false |
| fullWidth | 是否占满宽度 | boolean | false |
| icon | 图标 | ReactNode | - |
| iconPosition | 图标位置 | 'left' \| 'right' | 'left' |

### Events

| 事件名称 | 说明 | 回调参数 |
|----------|------|----------|
| onClick | 点击事件 | (event: MouseEvent) => void |

## 使用示例

### 基础按钮

```tsx
<Button onClick={handleClick}>点击我</Button>
```

### 变体按钮

```tsx
<Button variant="primary">主要按钮</Button>
<Button variant="secondary">次要按钮</Button>
<Button variant="text">文字按钮</Button>
<Button variant="danger">危险按钮</Button>
```

### 尺寸按钮

```tsx
<Button size="small">小按钮</Button>
<Button size="medium">中按钮</Button>
<Button size="large">大按钮</Button>
```

### 加载状态

```tsx
<Button loading>保存中...</Button>
```

### 带图标按钮

```tsx
<Button icon={<IconSearch />} iconPosition="left">
  搜索
</Button>

<Button icon={<IconArrowRight />} iconPosition="right">
  下一步
</Button>
```
```

## 四、组件测试规范

### 4.1 测试覆盖要求

**单元测试（100%覆盖）**
- 组件渲染（不同props）
- 用户交互（点击、输入、焦点）
- 状态变化（loading、disabled、error）
- 事件回调（onClick、onChange）

**集成测试**
- 组件组合使用
- 表单组件协同工作
- 与状态管理集成

**E2E测试**
- 关键用户流程
- 页面跳转
- 权限控制

### 4.2 测试工具

**React测试**
- **@testing-library/react** - 组件渲染和查询
- **@testing-library/user-event** - 用户交互
- **@testing-library/jest-dom** - 自定义匹配器
- **vitest** - 测试运行器

**Vue测试**
- **@vue/test-utils** - Vue组件测试
- **vitest** - 测试运行器

**E2E测试**
- **Playwright** - 现代E2E测试
- **Cypress** - E2E测试框架

### 4.3 测试编写规范

**AAA模式**
```typescript
// Arrange - 准备
describe('Button', () => {
  it('should call onClick when clicked', () => {
    // Arrange
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click</Button>);

    // Act
    const button = screen.getByRole('button');
    fireEvent.click(button);

    // Assert
    expect(handleClick).toHaveBeenCalledTimes(1);
  });
});
```

**测试命名**
- 使用描述性名称："should [行为] when [条件]"
- 避免"test1"、"test2"等模糊命名

**测试组织**
```typescript
describe('Button Component', () => {
  describe('Render', () => {
    it('should render with text', () => { /* ... */ });
    it('should render with icon', () => { /* ... */ });
  });

  describe('States', () => {
    it('should show loading', () => { /* ... */ });
    it('should disable when loading', () => { /* ... */ });
  });

  describe('Events', () => {
    it('should call onClick', () => { /* ... */ });
    it('should not call onClick when disabled', () => { /* ... */ });
  });
});
```
