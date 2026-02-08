# 前端技术栈与选型指南

## 一、技术栈总览

### 1.1 技术栈分类

**基础技术栈（必需）**
- HTML5 - 语义化标记
- CSS3 - 样式与布局
- JavaScript (ES6+) - 编程语言
- TypeScript - 类型系统

**框架层（三选一）**
- React 18 - Facebook开发的组件化框架
- Vue 3 - 渐进式JavaScript框架
- 原生JavaScript - 不依赖框架的原生开发

**构建工具**
- Vite - 新一代前端构建工具（推荐）
- Webpack - 模块打包器
- Parcel - 零配置构建工具

**样式方案**
- CSS Modules - CSS模块化方案
- Styled Components - CSS-in-JS（React）
- Tailwind CSS - 原子化CSS框架
- SCSS/Sass - CSS预处理器

**状态管理**
- Redux/Redux Toolkit - React状态管理
- Zustand - 轻量级React状态管理
- Pinia - Vue官方状态管理
- Vuex - Vue 2状态管理

**路由管理**
- React Router 6 - React路由管理
- Vue Router 4 - Vue路由管理

**HTTP客户端**
- Axios - 功能完整的HTTP库
- Fetch API - 原生HTTP请求
- React Query - 数据获取与缓存
- SWR - React数据获取

**UI组件库**
- Ant Design - 企业级React组件库
- Element Plus - Vue 3组件库
- Material-UI - React Material Design
- Chakra UI - 可组合的React组件库
- shadcn/ui - 可定制的组件库

## 二、React技术栈（推荐）

### 2.1 React开发环境

**项目初始化**
```bash
# 使用Vite创建React项目
npm create vite@latest my-app -- --template react-ts

# 进入项目目录
cd my-app

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

**核心依赖**
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.8.1",
    "zustand": "^4.3.6",
    "@tanstack/react-query": "^4.28.0",
    "axios": "^1.3.4",
    "antd": "^5.3.0"
  },
  "devDependencies": {
    "@types/react": "^18.0.27",
    "@types/react-dom": "^18.0.10",
    "@vitejs/plugin-react": "^3.1.0",
    "typescript": "^4.9.3",
    "vite": "^4.1.0",
    "vitest": "^0.29.8",
    "@testing-library/react": "^14.0.0",
    "@testing-library/jest-dom": "^5.16.5",
    "autoprefixer": "^10.4.14",
    "postcss": "^8.4.21",
    "tailwindcss": "^3.3.0"
  }
}
```

### 2.2 React项目结构

```
src/
├── assets/                      # 静态资源
│   ├── images/                  # 图片
│   ├── icons/                   # 图标
│   └── styles/                  # 全局样式
├── components/                  # 组件目录
│   ├── common/                  # 通用基础组件
│   │   ├── Button/              # 按钮组件
│   │   │   ├── Button.tsx       # 组件实现
│   │   │   ├── Button.module.css # 组件样式
│   │   │   ├── Button.test.tsx  # 组件测试
│   │   │   └── index.ts         # 导出
│   │   ├── Input/
│   │   ├── Modal/
│   │   └── Table/
│   ├── business/                # 业务组件
│   │   ├── UserForm/            # 用户表单
│   │   ├── UserTable/           # 用户表格
│   │   └── UserSearch/          # 用户搜索
├── hooks/                       # 自定义Hook
│   ├── useAuth.ts               # 认证Hook
│   ├── useDebounce.ts           # 防抖Hook
│   ├── useLocalStorage.ts       # 本地存储Hook
│   └── useRequest.ts            # 请求Hook
├── pages/                       # 页面组件
│   ├── Dashboard/               # 仪表盘
│   ├── Login/                   # 登录页
│   ├── UserList/                # 用户列表
│   │   ├── UserList.tsx
│   │   └── UserList.module.css
│   └── UserForm/                # 用户表单
├── routes/                      # 路由配置
│   ├── index.tsx                # 主路由
│   └── privateRoutes.tsx        # 私有路由
├── services/                    # API服务
│   ├── api.ts                   # Axios实例配置
│   ├── auth.ts                  # 认证API
│   └── user.ts                  # 用户API
├── store/                       # 状态管理
│   ├── index.ts                 # Store入口
│   ├── userStore.ts             # 用户Store
│   └── authStore.ts             # 认证Store
├── types/                       # TypeScript类型
│   ├── api.ts                   # API响应类型
│   ├── user.ts                  # 用户类型
│   └── index.ts                 # 类型导出
├── utils/                       # 工具函数
│   ├── request.ts               # 请求工具
│   ├── storage.ts               # 存储工具
│   ├── validate.ts              # 验证工具
│   └── index.ts                 # 工具导出
├── App.tsx                      # 根组件
├── main.tsx                     # 入口文件
└── index.css                    # 全局样式
```

### 2.3 React最佳实践

**组件开发规范**
```typescript
// Button.tsx - 基础组件示例
import { ButtonHTMLAttributes, ReactNode } from 'react';
import styles from './Button.module.css';

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  children: ReactNode;
  variant?: 'primary' | 'secondary' | 'text';
  size?: 'small' | 'medium' | 'large';
  loading?: boolean;
  fullWidth?: boolean;
}

export const Button = ({
  children,
  variant = 'primary',
  size = 'medium',
  loading = false,
  fullWidth = false,
  disabled,
  className = '',
  ...props
}: ButtonProps) => {
  const buttonClasses = [
    styles.button,
    styles[`button--${variant}`],
    styles[`button--${size}`],
    fullWidth && styles['button--full-width'],
    className,
  ].filter(Boolean).join(' ');

  return (
    <button
      className={buttonClasses}
      disabled={disabled || loading}
      {...props}
    >
      {loading && <span className={styles.spinner} />}
      {children}
    </button>
  );
};

export default Button;
```

**自定义Hook - 数据请求**
```typescript
// hooks/useRequest.ts
import { useState, useEffect, useCallback } from 'react';

interface RequestState<T> {
  data: T | null;
  loading: boolean;
  error: Error | null;
}

interface RequestConfig {
  manual?: boolean; // 是否手动触发
  onSuccess?: (data: any) => void;
  onError?: (error: Error) => void;
}

export function useRequest<T>(
  requestFn: (...args: any[]) => Promise<T>,
  config: RequestConfig = {}
) {
  const [state, setState] = useState<RequestState<T>>({
    data: null,
    loading: false,
    error: null,
  });

  const run = useCallback(async (...args: any[]) => {
    setState(prev => ({ ...prev, loading: true, error: null }));
    try {
      const data = await requestFn(...args);
      setState({ data, loading: false, error: null });
      config.onSuccess?.(data);
      return data;
    } catch (error) {
      const err = error instanceof Error ? error : new Error(String(error));
      setState({ data: null, loading: false, error: err });
      config.onError?.(err);
      throw err;
    }
  }, [requestFn, config.onSuccess, config.onError]);

  useEffect(() => {
    if (!config.manual) {
      run();
    }
  }, []);

  return {
    ...state,
    run,
    refresh: () => run(),
  };
}

// 使用示例
const { data, loading, error, run } = useRequest(getUserList, {
  manual: false, // 自动执行
});
```

**
状态管理 - Zustand**
```typescript
// store/userStore.ts
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface User {
  id: string;
  name: string;
  email: string;
  role: string;
}

interface UserState {
  users: User[];
  loading: boolean;
  total: number;
  page: number;
  pageSize: number;
  filters: Record<string, any>;
  fetchUsers: () => Promise<void>;
  createUser: (user: Omit<User, 'id'>) => Promise<void>;
  updateUser: (id: string, user: Partial<User>) => Promise<void>;
  deleteUser: (id: string) => Promise<void>;
  setPage: (page: number) => void;
  setFilters: (filters: Record<string, any>) => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set, get) => ({
      users: [],
      loading: false,
      total: 0,
      page: 1,
      pageSize: 20,
      filters: {},

      fetchUsers: async () => {
        set({ loading: true });
        try {
          const { page, pageSize, filters } = get();
          const response = await fetch('/api/users', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ page, pageSize, filters }),
          });
          const data = await response.json();
          set({ users: data.list, total: data.total, loading: false });
        } catch (error) {
          set({ loading: false });
          throw error;
        }
      },

      createUser: async (user) => {
        set({ loading: true });
        try {
          const response = await fetch('/api/users', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(user),
          });
          const newUser = await response.json();
          set((state) => ({ users: [...state.users, newUser], loading: false }));
        } catch (error) {
          set({ loading: false });
          throw error;
        }
      },

      updateUser: async (id, updates) => {
        set({ loading: true });
        try {
          const response = await fetch(`/api/users/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(updates),
          });
          const updatedUser = await response.json();
          set((state) => ({
            users: state.users.map((user) =>
              user.id === id ? { ...user, ...updatedUser } : user
            ),
            loading: false,
          }));
        } catch (error) {
          set({ loading: false });
          throw error;
        }
      },

      deleteUser: async (id) => {
        set({ loading: true });
        try {
          await fetch(`/api/users/${id}`, { method: 'DELETE' });
          set((state) => ({
            users: state.users.filter((user) => user.id !== id),
            loading: false,
          }));
        } catch (error) {
          set({ loading: false });
          throw error;
        }
      },

      setPage: (page) => set({ page }),
      setFilters: (filters) => set((state) => ({ filters: { ...state.filters, ...filters } })),
    }),
    {
      name: 'user-storage',
      partialize: (state) => ({
        filters: state.filters,
        pageSize: state.pageSize,
      }),
    }
  )
);
```

**API服务层**
```typescript
// services/api.ts
import axios, { AxiosInstance, AxiosRequestConfig } from 'axios';

const baseURL = import.meta.env.VITE_API_BASE_URL || '/api';

class ApiService {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL,
      timeout: 30000,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    this.client.interceptors.request.use(
      (config) => {
        const token = localStorage.getItem('token');
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => Promise.reject(error)
    );

    this.client.interceptors.response.use(
      (response) => response.data,
      (error) => {
        if (error.response?.status === 401) {
          localStorage.removeItem('token');
          window.location.href = '/login';
        }
        return Promise.reject(error);
      }
    );
  }

  async get<T>(url: string, config?: AxiosRequestConfig) {
    return this.client.get<T>(url, config);
  }

  async post<T>(url: string, data?: any, config?: AxiosRequestConfig) {
    return this.client.post<T>(url, data, config);
  }

  async put<T>(url: string, data?: any, config?: AxiosRequestConfig) {
    return this.client.put<T>(url, data, config);
  }

  async delete<T>(url: string, config?: AxiosRequestConfig) {
    return this.client.delete<T>(url, config);
  }
}

export const api = new ApiService();

// services/user.ts - 用户服务
import { api } from './api';

export interface User {
  id: string;
  name: string;
  email: string;
  role: string;
}

export interface UserListResponse {
  list: User[];
  total: number;
  page: number;
  pageSize: number;
}

export interface GetUserListParams {
  page?: number;
  pageSize?: number;
  name?: string;
  email?: string;
  role?: string;
}

export const userApi = {
  getList: (params: GetUserListParams) =>
    api.post<UserListResponse>('/users/list', params),

  getById: (id: string) =>
    api.get<User>(`/users/${id}`),

  create: (user: Omit<User, 'id'>) =>
    api.post<User>('/users', user),

  update: (id: string, user: Partial<User>) =>
    api.put<User>(`/users/${id}`, user),

  delete: (id: string) =>
    api.delete(`/users/${id}`),
};
```

## 三、Vue 3技术栈

### 3.1 Vue 3 组合式API

**项目初始化**
```bash
# 使用Vite创建Vue项目
npm create vite@latest my-app -- --template vue-ts
```

**组件开发示例**
```vue
<template>
  <button
    :class="buttonClasses"
    :disabled="disabled || loading"
    @click="handleClick"
  >
    <span v-if="loading" class="spinner"></span>
    <slot></slot>
  </button>
</template>

<script setup lang="ts">
import { computed } from 'vue';
import type { ButtonHTMLAttributes } from 'vue';

interface ButtonProps extends ButtonHTMLAttributes {
  variant?: 'primary' | 'secondary' | 'text';
  size?: 'small' | 'medium' | 'large';
  loading?: boolean;
  fullWidth?: boolean;
}

const props = withDefaults(defineProps<ButtonProps>(), {
  variant: 'primary',
  size: 'medium',
  loading: false,
  fullWidth: false,
});

const emit = defineEmits<{
  (e: 'click', event: MouseEvent): void;
}>();

const buttonClasses = computed(() => [
  'button',
  `button--${props.variant}`,
  `button--${props.size}`,
  props.fullWidth && 'button--full-width',
].filter(Boolean).join(' '));

const handleClick = (event: MouseEvent) => {
  emit('click', event);
};
</script>

<style scoped>
.button {
  padding: 8px 20px;
  font-size: 14px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
}

.button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.button--primary {
  background-color: var(--primary-color);
  color: white;
}

.button--secondary {
  background-color: transparent;
  color: var(--primary-color);
  border: 1px solid var(--primary-color);
}
</style>
```

**Pinia状态管理**
```typescript
// stores/userStore.ts
import { defineStore } from 'pinia';
import type { User } from '@/types';
import { userApi } from '@/services/user';

export interface GetUserListParams {
  page?: number;
  pageSize?: number;
  name?: string;
  email?: string;
  role?: string;
}

export const useUserStore = defineStore('user', {
  state: () => ({
    users: [] as User[],
    loading: false,
    total: 0,
    page: 1,
    pageSize: 20,
    filters: {} as Record<string, any>,
  }),

  getters: {
    // 计算属性
    hasUsers: (state) => state.users.length > 0,
    totalPages: (state) => Math.ceil(state.total / state.pageSize),
  },

  actions: {
    async fetchUsers() {
      this.loading = true;
      try {
        const params = {
          page: this.page,
          pageSize: this.pageSize,
          ...this.filters,
        };
        const { data } = await userApi.getList(params);
        this.users = data.list;
        this.total = data.total;
      } catch (error) {
        throw error;
      } finally {
        this.loading = false;
      }
    },

    async createUser(user: Omit<User, 'id'>) {
      this.loading = true;
      try {
        const { data } = await userApi.create(user);
        this.users.unshift(data);
        this.total += 1;
      } catch (error) {
        throw error;
      } finally {
        this.loading = false;
      }
    },

    setPage(page: number) {
      this.page = page;
    },

    setFilters(filters: Record<string, any>) {
      this.filters = { ...this.filters, ...filters };
      this.page = 1; // 重置页码
    },
  },

  persist: {
    // 数据持久化
    enabled: true,
    strategies: [
      {
        key: 'user-store',
        storage: localStorage,
        paths: ['filters', 'pageSize'],
      },
    ],
  },
});
```

**组件中使用Pinia**
```vue
<template>
  <div class="user-list">
    <!-- 搜索区域 -->
    <div class="search-area">
      <Input
        v-model="searchName"
        placeholder="搜索用户姓名"
        @input="handleSearch"
      />
      <Button @click="handleSearch">搜索</Button>
    </div>

    <!-- 表格 -->
    <Table
      :columns="columns"
      :data="userStore.users"
      :loading="userStore.loading"
      @selection-change="handleSelectionChange"
    />

    <!-- 分页 -->
    <Pagination
      v-model:current="userStore.page"
      :total="userStore.total"
      :page-size="userStore.pageSize"
      @change="handlePageChange"
    />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { storeToRefs } from 'pinia';
import { useUserStore } from '@/stores/userStore';
import { debounce } from 'lodash-es';

const userStore = useUserStore();
const searchName = ref('');

// 使用storeToRefs保持响应性
const { users, loading, page, total } = storeToRefs(userStore);

// 表头配置
const columns = [
  { title: '姓名', key: 'name', dataIndex: 'name' },
  { title: '邮箱', key: 'email', dataIndex: 'email' },
  { title: '角色', key: 'role', dataIndex: 'role' },
  {
    title: '操作',
    key: 'action',
    render: (record: User) => h(Button, { onClick: () => editUser(record) }, '编辑'),
  },
];

// 搜索（防抖）
const handleSearch = debounce(() => {
  userStore.setFilters({ name: searchName.value });
}, 300);

// 分页变化
const handlePageChange = (page: number) => {
  userStore.setPage(page);
};

// 批量选择
const selectedUsers = ref<User[]>([]);
const handleSelectionChange = (selection: User[]) => {
  selectedUsers.value = selection;
};

// 编辑用户
const editUser = (user: User) => {
  // 打开编辑弹窗
};

// 组件挂载时加载数据
onMounted(() => {
  userStore.fetchUsers();
});
</script>

<style scoped>
.user-list {
  padding: 24px;
}

.search-area {
  display: flex;
  gap: 16px;
  margin-bottom: 24px;
}
</style>
```

## 四、原生JavaScript方案

### 4.1 项目结构

```
src/
├── assets/
│   ├── css/
│   │   ├── normalize.css
│   │   ├── design-tokens.css
│   │   ├── components.css
│   │   └── main.css
│   ├── js/
│   │   ├── components/
│   │   │   ├── Button.js
│   │   │   ├── Input.js
│   │   │   ├── Modal.js
│   │   │   └── index.js
│   │   ├── services/
│   │   │   ├── api.js
│   │   │   ├── auth.js
│   │   │   └── user.js
│   │   ├── stores/
│   │   │   ├── authStore.js
│   │   │   └── userStore.js
│   │   ├── utils/
│   │   │   ├── http.js
│   │   │   ├── validation.js
│   │   │   └── storage.js
│   │   ├── router.js
│   │   └── app.js
│   └── images/
├── index.html
└── main.js
```

### 4.2 组件化方案

**Web Components基础组件**
```javascript
// components/Button.js
class CustomButton extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
  }

  static get observedAttributes() {
    return ['variant', 'size', 'disabled', 'loading'];
  }

  connectedCallback() {
    this.render();
  }

  attributeChangedCallback() {
    this.render();
  }

  render() {
    const variant = this.getAttribute('variant') || 'primary';
    const size = this.getAttribute('size') || 'medium';
    const disabled = this.hasAttribute('disabled');
    const loading = this.hasAttribute('loading');

    this.shadowRoot.innerHTML = `
      <style>
        :host {
          display: inline-flex;
        }

        button {
          padding: 8px 20px;
          font-size: 14px;
          border: none;
          border-radius: 4px;
          cursor: pointer;
          transition: all 0.2s;
          display: inline-flex;
          align-items: center;
          justify-content: center;
          gap: 8px;
        }

        button:disabled {
          opacity: 0.5;
          cursor: not-allowed;
        }

        .button--primary {
          background-color: var(--primary-color);
          color: white;
        }

        .button--secondary {
          background-color: transparent;
          color: var(--primary-color);
          border: 1px solid var(--primary-color);
        }

        .spinner {
          width: 16px;
          height: 16px;
          border: 2px solid transparent;
          border-top-color: currentColor;
          border-radius: 50%;
          animation: spin 1s linear infinite;
        }

        @keyframes spin {
          to { transform: rotate(360deg); }
        }
      </style>

      <button class="button--${variant} button--${size}" ${disabled ? 'disabled' : ''}>
        ${loading ? '<span class="spinner"></span>' : ''}
        <slot></slot>
      </button>
    `;
  }
}

customElements.define('custom-button', CustomButton);
```

**状态管理 - Event Bus**
```javascript
// utils/eventBus.js
class EventBus {
  constructor() {
    this.events = {};
  }

  on(event, callback) {
    if (!this.events[event]) {
      this.events[event] = [];
    }
    this.events[event].push(callback);
  }

  off(event, callback) {
    if (!this.events[event]) return;
    this.events[event] = this.events[event].filter(cb => cb !== callback);
  }

  emit(event, ...args) {
    if (!this.events[event]) return;
    this.events[event].forEach(callback => callback(...args));
  }
}

export const eventBus = new EventBus();
```

### 4.3 现代特性使用

**使用现代JavaScript（ES6+）**
```javascript
// 模块导入导出
import { api } from './services/api.js';

// 箭头函数
const fetchData = async () => {
  const data = await api.getUsers();
  return data;
};

// 解构赋值
const { name, email } = user;

// 默认参数
const createUser = (user, role = 'user') => {
  return { ...user, role };
};

// 模板字符串
const greeting = `Hello, ${user.name}!`;

// Optional Chaining
const role = user?.role?.name;

// Nullish Coalescing
const theme = userTheme ?? 'default';
```

**CSS变量与设计系统**
```css
/* assets/css/design-tokens.css */
:root {
  /* Colors */
  --color-primary-500: #1890ff;
  --color-primary-600: #096dd9;
  --color-success: #52c41a;
  --color-error: #ff4d4f;

  /* Typography */
  --font-family-standard: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  --font-size-md: 14px;

  /* Spacing */
  --space-4: 16px;

  /* Border radius */
  --radius-md: 4px;

  /* Shadows */
  --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.05);
}
```

**异步数据处理**
```javascript
// 使用Fetch API
const apiService = {
  get: async (url, options = {}) => {
    try {
      const response = await fetch(url, {
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
        },
        ...options,
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      return { success: true, data };
    } catch (error) {
      console.error('API Error:', error);
      return { success: false, error };
    }
  },

  post: (url, data, options = {}) => {
    return apiService.get(url, {
      method: 'POST',
      body: JSON.stringify(data),
      ...options,
    });
  },
};
```

**性能优化 - 虚拟滚动**
```javascript
// utils/virtualScroll.js
class VirtualScroll {
  constructor(container, itemHeight, totalItems, renderFn) {
    this.container = container;
    this.itemHeight = itemHeight;
    this.totalItems = totalItems;
    this.renderFn = renderFn;

    this.visibleItems = 0;
    this.buffer = 5; // 可视区域外多渲染的项目数

    this.init();
  }

  init() {
    this.container.style.overflowY = 'auto';
    this.container.style.position = 'relative';

    // 创建占位元素，用于撑开滚动条
    const spacer = document.createElement('div');
    spacer.style.height = `${this.totalItems * this.itemHeight}px`;
    this.container.appendChild(spacer);

    this.spacer = spacer;
    this.renderViewport();

    this.container.addEventListener('scroll', () => this.renderViewport());
  }

  renderViewport() {
    const scrollTop = this.container.scrollTop;
    const viewportHeight = this.container.clientHeight;

    const startIndex = Math.max(0, Math.floor(scrollTop / this.itemHeight) - this.buffer);
    const endIndex = Math.min(this.totalItems, Math.ceil((scrollTop + viewportHeight) / this.itemHeight) + this.buffer);

    const visibleItems = endIndex - startIndex;

    // 清空现有内容
    const existingContent = this.container.querySelector('.virtual-content');
    if (existingContent) {
      existingContent.remove();
    }

    // 渲染新内容
    const content = document.createElement('div');
    content.className = 'virtual-content';
    content.style.position = 'absolute';
    content.style.top = `${startIndex * this.itemHeight}px`;
    content.style.width = '100%';

    for (let i = startIndex; i < endIndex; i++) {
      const item = this.renderFn(i);
      content.appendChild(item);
    }

    this.container.appendChild(content);
  }
}

export { VirtualScroll };
```
