# 前端开发工程师技能使用手册

## 概述
前端开发工程师技能是将产品需求文档（PRD）和UI设计规范转化为高质量、可维护、可运行前端代码的专业能力。支持React、Vue、原生JavaScript技术栈，实现完整的用户界面、交互功能和API对接，输出符合工程化标准的前端项目代码。

## 技能定位

本Skill专为以下场景设计：
- **PRD到代码的转换**：解读产品需求文档，实现业务逻辑
- **设计稿还原**：根据UI设计规范实现像素级视觉还原
- **前端架构设计**：规划项目结构、路由、状态管理
- **组件化开发**：创建可复用的组件体系
- **API对接实现**：与后端API无缝集成
- **性能优化**：构建快速响应的用户体验
- **工程化部署**：完成自动化构建、测试、部署

## 使用方法

### 场景1：开发完整的前端项目

**需求**：用户需要一个完整的用户管理系统，包含增删改查、搜索筛选、分页、导出功能

**输入**：
```
我需要开发一个用户管理系统，包含：
- 用户列表显示
- 搜索和筛选
- 新增/编辑用户
- 删除用户
- 批量操作
- 分页
- 导出Excel
```

**Skill输出**：
1. 项目初始化配置（Vite + React + TypeScript）
2. 完整的目录结构
3. API层（Axios封装、用户接口）
4. 状态管理（Zustand）
5. 基础组件（表格、表单、搜索）
6. 页面组件（列表页、表单页）
7. 路由配置
8. 表单验证（Zod）
9. 测试覆盖
10. 部署配置

**触发关键词**：
- "开发[功能]系统/应用"
- "实现完整的[功能]"
- "前端项目开发"
- "搭建[技术栈]项目"

### 场景2：实现特定组件

**需求**：实现一个带搜索、筛选、分页的表格组件

**输入**：
```
我需要实现一个表格组件，要求：
- 显示用户数据
- 支持列排序
- 支持列筛选
- 支持分页
- 支持行选择
- 加载状态
- 空状态
```

**Skill输出**：
```typescript
// 组件实现
interface TableProps<T> {
  columns: Column<T>[];
  dataSource: T[];
  loading?: boolean;
  pagination?: PaginationConfig;
  rowSelection?: 'checkbox' | 'radio';
  // ...
}

export const Table = <T extends object>({
  columns,
  dataSource,
  loading,
  // ...
}: TableProps<T>) => {
  // 实现逻辑
  return (
    <div className={styles.table}>
      {/* 表格渲染 */}
    </div>
  );
};

// 列定义
export interface Column<T> {
  key: string;
  dataIndex?: string;
  title: React.ReactNode;
  width?: number;
  sortable?: boolean;
  render?: (value: any, record: T) => React.ReactNode;
}

// 使用示例
const columns: Column<User>[] = [
  { title: '姓名', dataIndex: 'name', sorter: true },
  { title: '邮箱', dataIndex: 'email' },
];

<Table<User> columns={columns} dataSource={users} />
```

**触发关键词**：
- "实现[组件名称]组件"
- "开发[组件]"
- "组件代码"

### 场景3：API对接实现

**需求**：实现用户管理API接口

**输入**：
```
帮我实现用户管理的API接口，包括：
- 获取列表
- 获取详情
- 创建
- 更新
- 删除
- 批量删除
- 导出
```

**Skill输出**：
```typescript
// API层封装
export interface User {
  id: string;
  name: string;
  email: string;
  role: string;
  // ...
}

export interface UserQuery {
  page?: number;
  pageSize?: number;
  name?: string;
  email?: string;
}

export const userApi = {
  // 获取列表
  getUsers: (params: UserQuery) =>
    http.post<Response<User[]>>('/users/list', params),

  // 获取详情
  getUserById: (id: string) =>
    http.get<User>(`/users/${id}`),

  // 创建
  createUser: (data: CreateUserDto) =>
    http.post<User>('/users', data),

  // 更新
  updateUser: (id: string, data: UpdateUserDto) =>
    http.put<User>(`/users/${id}`, data),

  // 删除
  deleteUser: (id: string) =>
    http.delete(`/users/${id}`),

  // 批量删除
  batchDeleteUsers: (ids: string[]) =>
    http.post('/users/batch-delete', { ids }),

  // 导出
  exportUsers: (params: UserQuery) =>
    http.post('/users/export', params, {
      responseType: 'blob',
    }),
};

// 使用示例
const { data: users } = await userApi.getUsers({ page: 1, pageSize: 20 });
```

**触发关键词**：
- "实现[功能]API"
- "对接[接口]"
- "API接口"

### 场景4：状态管理实现

**需求**：使用Zustand实现用户状态管理

**输入**：
```
我需要用Zustand管理用户列表状态，包括：
- users列表
- loading状态
- pagination分页
- queryParams查询参数
- 获取数据的方法
- 增删改查的方法
```

**Skill输出**：
```typescript
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import type { User, UserQuery } from '@/types';

interface UserState {
  users: User[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  queryParams: UserQuery;

  fetchUsers: () => Promise<void>;
  createUser: (data: CreateUserDto) => Promise<void>;
  updateUser: (id: string, data: UpdateUserDto) => Promise<void>;
  deleteUser: (id: string) => Promise<void>;
  setQueryParams: (params: Partial<UserQuery>) => void;
  setPagination: (pagination: Partial<UserState['pagination']>) => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set, get) => ({
      users: [],
      loading: false,
      pagination: { current: 1, pageSize: 20, total: 0 },
      queryParams: {},

      fetchUsers: async () => {
        set({ loading: true });
        try {
          const { pagination, queryParams } = get();
          const response = await userApi.getUsers({
            page: pagination.current,
            pageSize: pagination.pageSize,
            ...queryParams,
          });
          set({
            users: response.list,
            pagination: { ...pagination, total: response.total },
          });
        } finally {
          set({ loading: false });
        }
      },

      createUser: async (data) => {
        // ...
      },

      updateUser: async (id, data) => {
        // ...
      },

      deleteUser: async (id) => {
        // ...
      },
    }),
    {
      name: 'user-store',
      partialize: (state) => ({
        queryParams: state.queryParams,
      }),
    }
  )
);

// 使用示例
const {
  users,
  loading,
  pagination,
  fetchUsers,
  setQueryParams,
} = useUserStore();

useEffect(() => {
  fetchUsers();
}, []);
```

**触发关键词**：
- "状态管理"
- "Zustand/Pinia/Store"
- "全局状态"

### 场景5：性能优化方案

**需求**：大型用户列表性能优化

**输入**：
```
用户列表有10000条数据，需要优化性能
```

**Skill输出**：
```typescript
// 1. 虚拟滚动优化
import { FixedSizeList as List } from 'react-window';
import { memo } from 'react';

const Row = memo(({ index, style, data }: any) => {
  const user = data[index];
  return (
    <div style={style} className="user-row">
      {/* 行内容 */}
    </div>
  );
});

const VirtualUserList = ({ users }: { users: User[] }) => (
  <List
    height={600}
    itemCount={users.length}
    itemSize={48}
    width="100%"
    itemData={users}
  >
    {Row}
  </List>
);

// 2. React.memo优化
export const UserCard = memo(function UserCard({ user }: { user: User }) {
  // 组件逻辑
});

// 3. 使用useMemo缓存计算
const filteredUsers = useMemo(() => {
  return users.filter(u => u.active);
}, [users]);

// 4. 图片懒加载
const LazyImage = ({ src, alt }: { src: string; alt: string }) => {
  const imgRef = useRef<HTMLImageElement>(null);
  const [inView, setInView] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            setInView(true);
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '100px' }
    );

    if (imgRef.current) {
      observer.observe(imgRef.current);
    }

    return () => observer.disconnect();
  }, []);

  return (
    <img
      ref={imgRef}
      src={inView ? src : undefined}
      alt={alt}
      loading="lazy"
    />
  );
};

// 5. 代码分割
const HeavyComponent = lazy(() => import('@/components/HeavyComponent'));

const App = () => (
  <Suspense fallback={<div>Loading...</div>}>
    <HeavyComponent />
  </Suspense>
);
```

**触发关键词**：
- "优化性能"
- "大数据列表"
- "虚拟滚动"
- "代码分割"
- "懒加载"

## 核心能力详解

### 1. PRD需求分析

**能力描述**：
解读产品需求文档，提取关键功能点、业务逻辑、用户场景，转化为前端实现方案

**分析要点**：
```
输入：需求文档
↓
- 用户角色识别
- 功能清单梳理
- 业务流程理解
- 技术约束评估
↓
输出：技术方案
- 页面结构规划
- 组件层次设计
- API接口清单
- 状态管理设计
- 性能要求
- 浏览器兼容性
```

**输出示例**：
```markdown
## 需求分析结果

### 用户角色
- 管理员：完整权限
- 普通用户：只读权限

### 功能清单
1. 用户列表（P0）
2. 搜索筛选（P0）
3. 用户创建（P0）
4. 用户编辑（P1）
5. 用户删除（P1）
6. 批量操作（P2）
7. 数据导出（P3）

### 页面规划
- /users 列表页
- /users/new 创建页
- /users/:id 详情页
- /users/:id/edit 编辑页

### API清单
- POST /users/list 获取列表
- GET /users/:id 获取详情
- POST /users 创建
- PUT /users/:id 更新
- DELETE /users/:id 删除
```

### 2. 设计规范还原

**能力描述**：
根据UI设计稿还原视觉和交互效果

**还原要素**：
```
- 颜色：主色、辅助色、功能色
- 字体：标题、正文、辅助文字
- 间距：8点栅格系统
- 布局：响应式断点
- 组件：按钮、输入框、表格等
- 交互：悬停、激活、禁用、加载、错误
- 动画：过渡效果
- 图标：图标字体/SVG
```

**CSS变量示例**：
```css
:root {
  --color-primary-500: #1890ff;
  --color-success: #52c41a;
  --color-error: #ff4d4f;

  --font-size-h1: 32px;
  --font-size-md: 14px;

  --space-4: 16px;
  --space-8: 32px;

  --radius-md: 4px;

  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
}
```

### 3. 前端架构设计

**架构要素**：
- **项目结构**：标准化的目录组织
- **技术选型**：框架、库、工具
- **模块化**：组件、服务、工具函数分离
- **状态管理**：全局状态 vs 局部状态
- **路由设计**：页面层级、嵌套路由
- **API设计**：统一封装、错误处理
- **样式方案**：CSS Modules/Tailwind/Styled Components
- **构建配置**：Vite/Webpack优化

**推荐架构**：
```
src/
├── api/           # API服务层
├── assets/        # 静态资源
├── components/    # 组件
│   ├── common/    # 基础组件
│   └── business/  # 业务组件
├── hooks/         # 自定义Hook
├── pages/         # 页面组件
├── stores/        # 状态管理
├── types/         # TypeScript类型
├── utils/         # 工具函数
└── routes/        # 路由配置
```

### 4. 组件化开发

**组件设计原则**：
- 单一职责
- 可复用性
- 可组合性
- 可测试性
- 无侵入性

**组件层次**：
```
页面级组件（Page）
  ↓
业务组件（Container）
  ↓
基础组件（Presentational）
  ↓
原子组件（Atoms）
```

**组件接口设计**：
```typescript
// Props接口设计
interface ButtonProps {
  variant?: 'primary' | 'secondary' | 'text';
  size?: 'small' | 'medium' | 'large';
  loading?: boolean;
  disabled?: boolean;
  onClick?: (event: MouseEvent) => void;
  children: React.ReactNode;
}

// 状态管理
const [loading, setLoading] = useState(false);

// 事件处理
const handleClick = (e: MouseEvent) => {
  onClick?.(e);
};

// 渲染
return (
  <button
    className={classNames(styles.button, styles[`button--${variant}`])}
    disabled={disabled || loading}
    onClick={handleClick}
  >
    {loading && <Spinner />}
    {children}
  </button>
);
```

### 5. 交互功能实现

**交互类型**：
- 表单提交
- 数据加载
- 状态管理
- 路由跳转
- 错误处理
- 反馈提示

**信号处理**：
```typescript
// 加载状态
const [loading, setLoading] = useState(false);
const [error, setError] = useState<Error | null>(null);
const [data, setData] = useState<T | null>(null);

const fetchData = async () => {
  setLoading(true);
  setError(null);
  try {
    const data = await api.fetch();
    setData(data);
  } catch (err) {
    setError(err);
  } finally {
    setLoading(false);
  }
};

// 乐观更新
const handleLike = async (postId: string) => {
  // 立即更新UI
  setLikes(prev => prev + 1);

  try {
    await api.likePost(postId);
  } catch (error) {
    // 失败回滚
    setLikes(prev => prev - 1);
  }
};
```

### 6. API数据对接

**HTTP封装**：
```typescript
// Axios实例配置
const http = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 请求拦截器
http.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// 响应拦截器
http.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// API封装
export const userApi = {
  getUsers: (params: UserQuery) =>
    http.post<Response<User[]>>('/users/list', params),

  createUser: (data: CreateUserDto) =>
    http.post<User>('/users', data),

  updateUser: (id: string, data: UpdateUserDto) =>
    http.put<User>(`/users/${id}`, data),

  deleteUser: (id: string) =>
    http.delete(`/users/${id}`),
};
```

**数据获取Hook**：
```typescript
// useRequest Hook
import { useState, useEffect } from 'react';

function useRequest<T>(
  requestFn: () => Promise<T>,
  options: { manual?: boolean } = {}
) {
  const [data, setData] = useState<T | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<Error | null>(null);

  const run = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await requestFn();
      setData(result);
      return result;
    } catch (err) {
      setError(err);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (!options.manual) {
      run();
    }
  }, []);

  return { data, loading, error, run };
}

// 使用
const { data: users, loading, error, run: refetch } = useRequest(() =>
  userApi.getUsers({ page: 1, pageSize: 20 })
);
```

### 7. 响应式适配

**响应式断点**：
```css
/* 移动优先 */
.container {
  width: 100%;
  padding: 0 16px;
}

/* 平板端 */
@media (min-width: 768px) {
  .container {
    max-width: 750px;
    margin: 0 auto;
    padding: 0 24px;
  }

  .grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }
}

/* 桌面端 */
@media (min-width: 1024px) {
  .container {
    max-width: 1200px;
  }

  .grid {
    grid-template-columns: repeat(3, 1fr);
  }
}

/* 大屏 */
@media (min-width: 1440px) {
  .container {
    max-width: 1400px;
  }
}
```

**响应式工具Hook**：
```typescript
// hooks/useMediaQuery.ts
import { useState, useEffect } from 'react';

function useMediaQuery(query: string) {
  const [matches, setMatches] = useState(false);

  useEffect(() => {
    const media = window.matchMedia(query);
    setMatches(media.matches);

    const listener = () => setMatches(media.matches);
    media.addEventListener('change', listener);

    return () => media.removeEventListener('change', listener);
  }, [query]);

  return matches;
}

// 使用
const isMobile = useMediaQuery('(max-width: 768px)');
const isTablet = useMediaQuery('(min-width: 768px) and (max-width: 1024px)');
const isDesktop = useMediaQuery('(min-width: 1024px)');

return (
  <div className={isMobile ? 'layout--mobile' : 'layout--desktop'}>
    {/* 内容 */}
  </div>
);
```

### 8. 性能优化

**优化策略**：
```typescript
// 1. 代码分割
const LazyComponent = lazy(() => import('./LazyComponent'));

// 2. 虚拟滚动
import { FixedSizeList as List } from 'react-window';

// 3. React.memo优化
const ExpensiveComponent = memo(function ExpensiveComponent({ data }: Props) {
  // 复杂渲染逻辑
});

// 4. useMemo缓存计算
const filteredData = useMemo(() => {
  return data.filter(item => item.active);
}, [data]);

// 5. useCallback缓存函数
const handleSubmit = useCallback((values) => {
  onSubmit(values);
}, [onSubmit]);

// 6. 图片懒加载
const LazyImage = ({ src, alt }: { src: string; alt: string }) => {
  const imgRef = useRef<HTMLImageElement>(null);
  const [inView, setInView] = useState(false);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            setInView(true);
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '100px' }
    );

    if (imgRef.current) {
      observer.observe(imgRef.current);
    }

    return () => observer.disconnect();
  }, []);

  return (
    <img
      ref={imgRef}
      src={inView ? src : undefined}
      alt={alt}
      loading="lazy"
    />
  );
};
```

**性能监控**：
```typescript
// measureWebVitals.ts
export const measureWebVitals = () => {
  // LCP、FID、CLS监控
  new PerformanceObserver((entryList) => {
    for (const entry of entryList.getEntries()) {
      console.log('LCP:', entry.startTime);
    }
  }).observe({ type: 'largest-contentful-paint', buffered: true });
};
```

### 9. 代码质量保证

**测试覆盖**：
```typescript
// 单元测试
import { describe, it, expect } from 'vitest';

describe('Button', () => {
  it('should render', () => {
    render(<Button>Click</Button>);
    expect(screen.getByText('Click')).toBeInTheDocument();
  });

  it('should call onClick', () => {
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click</Button>);

    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).tobecalledTimes(1);
  });
});

// E2E测试
import { test, expect } from '@playwright/test';

test('user flow', async ({ page }) => {
  await page.goto('/users');
  await page.click('button:has-text("新建")');
  await page.fill('input[name="name"]', 'Test');
  await page.click('button[type="submit"]');

  await expect(page.locator('.toast')).toContainText('创建成功');
});
```

**类型安全**：
```typescript
// 使用TypeScript确保类型安全
interface User {
  id: string;
  name: string;
  email: string;
}

interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

const getUser = async (id: string): Promise<ApiResponse<User>> => {
  const response = await http.get<ApiResponse<User>>(`/users/${id}`);
  return response.data;
};
```

### 10. 工程化部署

**Docker配置**：
```dockerfile
# 构建阶段
FROM node:18-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build

# 运行阶段
FROM nginx:alpine
COPY --from=builder /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
```

**CI/CD配置**：
```yaml
# GitHub Actions
name: CI/CD

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'
      - run: npm ci
      - run: npm run lint
      - run: npm run test:ci
      - run: npm run build

  deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: amondnet/vercel-action@v25
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
```

## 最佳实践

### ✅ 要做

**代码质量**
- 使用TypeScript确保类型安全
- 编写测试（单元测试、集成测试、E2E测试）
- 遵循ESLint规范
- 使用Prettier格式化代码
- 编写清晰的注释和文档

**性能优化**
- 代码分割（路由级、组件级）
- 图片懒加载和优化
- 使用React.memo/ useMemo / useCallback
- 虚拟滚动优化大数据列表
- 关键资源预加载

**用户体验**
- 加载状态指示
- 错误边界处理
- 表单验证和反馈
- 响应式设计
- 无障碍支持

**工程化**
- 使用CI/CD自动化部署
- Docker容器化
- 环境变量管理
- 监控和错误追踪
- 性能监控（Web Vitals）

### ❌ 不要做

**代码质量**
- ❌ 避免any类型（TypeScript）
- ❌ 避免魔法数字和字符串
- ❌ 避免代码重复
- ❌ 避免大文件（超过500行）
- ❌ 避免回调地狱

**性能**
- ❌ 避免不必要的重新渲染
- ❌ 避免大体积依赖
- ❌ 避免饥饿加载（一次性加载所有资源）
- ❌ 避免内联样式（使用CSS类）

**可维护性**
- ❌ 避免硬编码值（使用常量和配置）
- ❌ 避免嵌套过深（组件层级）
- ❌ 避免组件过于臃肿
- ❌ 避免过度抽象（适度抽象）

## 参考文档

### Reference文档清单

| 文档名称 | 主要内容 | 适用场景 |
|----------|----------|----------|
| **REFERENCE_TECH_STACK.md** | 前端技术栈选型指南 | 技术选型 |
| **REFERENCE_COMPONENT_STANDARDS.md** | 组件开发规范 | 组件设计 |
| **REFERENCE_PERFORMANCE.md** | 工程化与性能优化 | 性能优化 |

### 文档结构

```
技术栈选型
├── React技术栈
├── Vue技术栈
└── 原生JavaScript

组件规范
├── 设计原则
├── 文件结构
├── 测试规范
└── 文档模板

性能优化
├── 工程化配置
├── 性能优化策略
├── 测试策略
└── 部署CI/CD
```

### 示例清单

| 示例名称 | 功能点 | 技术重点 |
|----------|--------|----------|
| **示例1：用户管理系统** | 完整的CRUD系统 | React + Zustand + Ant Design + 表单验证 + 性能优化 |

**包含功能**：
- 用户列表（虚拟滚动）
- 搜索筛选
- 表单验证（Zod）
- 状态管理（Zustand）
- 路由配置
- 权限管理
- 批量操作
- 数据导出

### 触发关键词清单

**完整功能开发**
- "开发[功能]系统/应用"
- "实现完整的[功能]"
- "前端项目开发"
- "搭建[技术栈]项目"

**组件开发**
- "实现[组件名称]组件"
- "开发[组件]"
- "组件代码"

**API对接**
- "实现[功能]API"
- "对接[接口]"
- "API接口"

**状态管理**
- "状态管理"
- "Zustand/Pinia/Store"
- "全局状态"

**性能优化**
- "优化性能"
- "大数据列表"
- "虚拟滚动"
- "代码分割"

## 输出物清单

### 标准交付物

**项目代码**
1. 完整的前端项目源代码
2. TypeScript类型定义
3. 组件实现和样式
4. 状态管理代码
5. API对接代码
6. 路由配置
7. 工具函数

**配置文件**
1. package.json（依赖清单）
2. tsconfig.json（TypeScript配置）
3. vite.config.ts（构建配置）
4. .eslintrc.js（代码规范）
5. .env.*（环境变量）

**文档**
1. API接口文档
2. 组件说明文档
3. 页面说明文档
4. 部署文档

**测试**
1. 单元测试代码
2. E2E测试代码

### 文档示例

**组件文档**
```markdown
# Button 组件

## 概述
用于触发操作

## Props
| 参数 | 说明 | 类型 | 默认值 |
|------|------|------|--------|
| variant | 变体 | 'primary'\|'secondary' | 'primary' |
| size | 尺寸 | 'small'\|'medium'\|'large' | 'medium' |
| loading | 加载中 | boolean | false |
| disabled | 禁用 | boolean | false |
| onClick | 点击事件 | (e) => void | - |

## 示例
```tsx
<Button variant="primary" onClick={handleClick}>
  点击我
</Button>
```

## 注意事项
- 支持所有button原生属性
```

**API文档**
```markdown
# 用户API

## getUsers
获取用户列表

### 请求
```typescript
POST /users/list

interface Params {
  page: number;
  pageSize: number;
  name?: string;
}
```

### 响应
```typescript
interface Response {
  list: User[];
  total: number;
}
```
```

## 版本历史

- **v1.0**：完整的前端开发工程师技能包
  - 支持React/Vue/原生JS技术栈
  - 完整的组件规范
  - 性能优化指南
  - 工程化最佳实践
  - 详细的用户管理示例（10步完整实现）

## 技术支持

使用过程中的问题或建议，可联系前端工程专家团队。

需要进一步的技术咨询、代码审查、架构设计或性能优化，随时联系！

## 文档结束

*前端开发工程技能包已就绪，随时待命！🚀*
