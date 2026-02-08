# 前端开发技能使用示例

## 示例1：用户管理CRUD系统

### 场景描述
为B2B SaaS产品开发完整的用户管理系统，包括：
1. 用户列表（分页、搜索、筛选、排序）
2. 用户详情查看
3. 用户创建/编辑（表单验证）
4. 用户删除（批量操作）
5. 权限管理（角色分配）

### 技术栈选择
- **框架**：React 18 + TypeScript
- **状态管理**：Zustand
- **HTTP客户端**：Axios + React Query
- **UI库**：Ant Design
- **表单**：React Hook Form + Zod验证
- **路由**：React Router v6
- **构建工具**：Vite

### 第一步：项目初始化与结构

**项目结构**
```
user-management/
├── src/
│   ├── api/
│   │   ├── http.ts          # Axios实例配置
│   │   └── user.ts          # 用户API
│   ├── components/
│   │   ├── UserTable/       # 用户表格组件
│   │   ├── UserForm/        # 用户表单组件
│   │   ├── UserSearch/      # 用户搜索组件
│   │   └── UserModal/       # 用户模态框
│   ├── hooks/
│   │   └── useUserStore.ts  # 用户状态管理
│   ├── pages/
│   │   ├── UserListPage.tsx # 用户列表页
│   │   └── UserFormPage.tsx # 用户表单页
│   ├── types/
│   │   └── user.ts          # 用户类型定义
│   ├── utils/
│   │   └── validation.ts    # 验证工具
│   ├── App.tsx
│   └── main.tsx
├── package.json
└── vite.config.ts
```

**依赖安装**
```bash
npm install react@^18 react-dom@^18
npm install -D @types/react @types/react-dom

# 状态管理
npm install zustand

# HTTP客户端
npm install axios @tanstack/react-query

# UI组件
npm install antd

# 表单和验证
npm install react-hook-form @hookform/resolvers zod

# 路由
npm install react-router-dom
npm install -D @types/react-router-dom

# 工具库
npm install lodash-es date-fns
npm install -D @types/lodash-es
```

### 第二步：API层设计

**HTTP实例配置（api/http.ts）**
```typescript
import axios, { AxiosInstance, AxiosRequestConfig } from 'axios';

const baseURL = import.meta.env.VITE_API_BASE_URL || '/api';

class HttpService {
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

export const http = new HttpService();
```

**用户API（api/user.ts）**
```typescript
import { http } from './http';
import type { User, UserListResponse, CreateUserDto, UpdateUserDto } from '@/types/user';

export interface UserQueryParams {
  page?: number;
  pageSize?: number;
  name?: string;
  email?: string;
  role?: string;
  status?: string;
}

export const userApi = {
  // 获取用户列表
  getUsers: (params: UserQueryParams) =>
    http.post<UserListResponse>('/users/list', params),

  // 获取单个用户
  getUserById: (id: string) =>
    http.get<User>(`/users/${id}`),

  // 创建用户
  createUser: (data: CreateUserDto) =>
    http.post<User>('/users', data),

  // 更新用户
  updateUser: (id: string, data: UpdateUserDto) =>
    http.put<User>(`/users/${id}`, data),

  // 删除用户
  deleteUser: (id: string) =>
    http.delete(`/users/${id}`),

  // 批量删除
  batchDeleteUsers: (ids: string[]) =>
    http.post('/users/batch-delete', { ids }),

  // 导出用户
  exportUsers: (params: UserQueryParams) =>
    http.post('/users/export', params, {
      responseType: 'blob',
    }),
};
```

### 第三步：类型定义

**用户类型（types/user.ts）**
```typescript
export interface User {
  id: string;
  name: string;
  email: string;
  phone?: string;
  role: 'admin' | 'user' | 'guest';
  status: 'active' | 'inactive' | 'pending';
  avatar?: string;
  department?: string;
  createTime: string;
  updateTime: string;
  lastLoginTime?: string;
}

export interface UserListResponse {
  list: User[];
  total: number;
  page: number;
  pageSize: number;
}

export interface CreateUserDto {
  name: string;
  email: string;
  phone?: string;
  role: string;
  department?: string;
  password?: string;
}

export interface UpdateUserDto {
  name?: string;
  email?: string;
  phone?: string;
  role?: string;
  department?: string;
  status?: string;
}

export interface UserQueryParams {
  page?: number;
  pageSize?: number;
  name?: string;
  email?: string;
  role?: string;
  status?: string;
  sortField?: string;
  sortOrder?: 'ascend' | 'descend';
}
```

### 第四步：状态管理设计

**用户状态管理（hooks/useUserStore.ts）**
```typescript
import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import { userApi } from '@/api/user';
import type { User, UserQueryParams, CreateUserDto, UpdateUserDto } from '@/types/user';

interface UserState {
  users: User[];
  loading: boolean;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  queryParams: UserQueryParams;
  selectedUsers: string[];

  fetchUsers: () => Promise<void>;
  createUser: (data: CreateUserDto) => Promise<void>;
  updateUser: (id: string, data: UpdateUserDto) => Promise<void>;
  deleteUser: (id: string) => Promise<void>;
  batchDeleteUsers: (ids: string[]) => Promise<void>;
  setQueryParams: (params: Partial<UserQueryParams>) => void;
  setPagination: (pagination: Partial<UserState['pagination']>) => void;
  setSelectedUsers: (selected: string[]) => void;
  clearQueryParams: () => void;
}

export const useUserStore = create<UserState>()(
  persist(
    (set, get) => ({
      users: [],
      loading: false,
      pagination: {
        current: 1,
        pageSize: 20,
        total: 0,
      },
      queryParams: {},
      selectedUsers: [],

      fetchUsers: async () => {
        set({ loading: true });
        try {
          const { pagination, queryParams } = get();
          const params = {
            page: pagination.current,
            pageSize: pagination.pageSize,
            ...queryParams,
          };

          const response = await userApi.getUsers(params);

          set({
            users: response.list,
            pagination: {
              ...pagination,
              total: response.total,
            },
          });
        } catch (error) {
          throw error;
        } finally {
          set({ loading: false });
        }
      },

      createUser: async (data) => {
        set({ loading: true });
        try {
          await userApi.createUser(data);
          await get().fetchUsers();
        } catch (error) {
          throw error;
        } finally {
          set({ loading: false });
        }
      },

      updateUser: async (id, data) => {
        set({ loading: true });
        try {
          await userApi.updateUser(id, data);
          await get().fetchUsers();
        } catch (error) {
          throw error;
        } finally {
          set({ loading: false });
        }
      },

      deleteUser: async (id) => {
        set({ loading: true });
        try {
          await userApi.deleteUser(id);
          await get().fetchUsers();
        } catch (error) {
          throw error;
        } finally {
          set({ loading: false });
        }
      },

      batchDeleteUsers: async (ids) => {
        set({ loading: true });
        try {
          await userApi.batchDeleteUsers(ids);
          await get().fetchUsers();
        } catch (error) {
          throw error;
        } finally {
          set({ loading: false });
        }
      },

      setQueryParams: (params) => {
        set((state) => ({
          queryParams: { ...state.queryParams, ...params },
        }));
      },

      setPagination: (pagination) => {
        set((state) => ({
          pagination: { ...state.pagination, ...pagination },
        }));
      },

      setSelectedUsers: (selected) => {
        set({ selectedUsers: selected });
      },

      clearQueryParams: () => {
        set({
          queryParams: {},
          pagination: { ...get().pagination, current: 1 },
        });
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
```

### 第五步：基础组件开发

**UserTable组件（components/UserTable/UserTable.tsx）**
```typescript
import { Table, Space, Button, Tag, Avatar } from 'antd';
import type { ColumnsType } from 'antd/es/table';
import { EditOutlined, DeleteOutlined } from '@ant-design/icons';
import { useUserStore } from '@/hooks/useUserStore';
import type { User } from '@/types/user';

interface UserTableProps {
  onEdit?: (user: User) => void;
  onDelete?: (user: User) => void;
  onBatchDelete?: (ids: string[]) => void;
}

export const UserTable = ({
  onEdit,
  onDelete,
  onBatchDelete,
}: UserTableProps) => {
  const {
    users,
    loading,
    pagination,
    selectedUsers,
    fetchUsers,
    setPagination,
    setSelectedUsers,
  } = useUserStore();

  const columns: ColumnsType<User> = [
    {
      title: '头像',
      dataIndex: 'avatar',
      key: 'avatar',
      render: (avatar: string, record: User) => (
        <Avatar src={avatar}>{record.name[0]}</Avatar>
      ),
    },
    {
      title: '姓名',
      dataIndex: 'name',
      key: 'name',
      sorter: true,
    },
    {
      title: '邮箱',
      dataIndex: 'email',
      key: 'email',
      sorter: true,
    },
    {
      title: '角色',
      dataIndex: 'role',
      key: 'role',
      render: (role: string) => {
        const roleMap = {
          admin: { color: 'red', text: '管理员' },
          user: { color: 'blue', text: '普通用户' },
          guest: { color: 'gray', text: '访客' },
        };
        const config = roleMap[role as keyof typeof roleMap];
        return <Tag color={config.color}>{config.text}</Tag>;
      },
      filters: [
        { text: '管理员', value: 'admin' },
        { text: '普通用户', value: 'user' },
        { text: '访客', value: 'guest' },
      ],
      onFilter: (value, record) => record.role === value,
    },
    {
      title: '状态',
      dataIndex: 'status',
      key: 'status',
      render: (status: string) => {
        const statusMap = {
          active: { color: 'green', text: '已激活' },
          inactive: { color: 'red', text: '已禁用' },
          pending: { color: 'orange', text: '待审核' },
        };
        const config = statusMap[status as keyof typeof statusMap];
        return <Tag color={config.color}>{config.text}</Tag>;
      },
    },
    {
      title: '创建时间',
      dataIndex: 'createTime',
      key: 'createTime',
      sorter: true,
      render: (value: string) => new Date(value).toLocaleDateString(),
    },
    {
      title: '操作',
      key: 'action',
      fixed: 'right',
      width: 120,
      render: (_, record: User) => (
        <Space>
          <Button
            type="text"
            icon={<EditOutlined />}
            onClick={() => onEdit?.(record)}
          />
          <Button
            type="text"
            danger
            icon={<DeleteOutlined />}
            onClick={() => onDelete?.(record)}
          />
        </Space>
      ),
    },
  ];

  const handleTableChange = (newPagination: any, filters: any, sorter: any) => {
    setPagination({
      current: newPagination.current,
      pageSize: newPagination.pageSize,
    });

    // 触发重新加载
    fetchUsers();
  };

  const rowSelection = {
    selectedRowKeys: selectedUsers,
    onChange: (selectedRowKeys: React.Key[], selectedRows: User[]) => {
      setSelectedUsers(selectedRowKeys as string[]);
      onBatchDelete?.(selectedRowKeys as string[]);
    },
  };

  return (
    <Table
      rowKey="id"
      columns={columns}
      dataSource={users}
      loading={loading}
      pagination={{
        ...pagination,
        showSizeChanger: true,
        showQuickJumper: true,
        showTotal: (total) => `共 ${total} 条记录`,
      }}
      rowSelection={rowSelection}
      onChange={handleTableChange}
      scroll={{ x: 1200 }}
    />
  );
};
```

**UserSearch组件（components/UserSearch/UserSearch.tsx）**
```typescript
import { Form, Input, Select, Button, Row, Col, Space } from 'antd';
import { SearchOutlined, ReloadOutlined } from '@ant-design/icons';
import { useUserStore } from '@/hooks/useUserStore';
import type { UserQueryParams } from '@/types/user';

export const UserSearch = () => {
  const [form] = Form.useForm();
  const { setQueryParams, clearQueryParams, fetchUsers } = useUserStore();

  const handleSearch = (values: UserQueryParams) => {
    setQueryParams(values);
    fetchUsers();
  };

  const handleReset = () => {
    form.resetFields();
    clearQueryParams();
    fetchUsers();
  };

  return (
    <Form
      form={form}
      onFinish={handleSearch}
      layout="vertical"
    >
      <Row gutter={16}>
        <Col xs={24} sm={12} md={8} lg={6}>
          <Form.Item name="name" label="姓名">
            <Input placeholder="请输入姓名" allowClear />
          </Form.Item>
        </Col>
        <Col xs={24} sm={12} md={8} lg={6}>
          <Form.Item name="email" label="邮箱">
            <Input placeholder="请输入邮箱" allowClear />
          </Form.Item>
        </Col>
        <Col xs={24} sm={12} md={8} lg={6}>
          <Form.Item name="role" label="角色">
            <Select placeholder="请选择角色" allowClear>
              <Select.Option value="admin">管理员</Select.Option>
              <Select.Option value="user">普通用户</Select.Option>
              <Select.Option value="guest">访客</Select.Option>
            </Select>
          </Form.Item>
        </Col>
        <Col xs={24} sm={12} md={8} lg={6}>
          <Form.Item name="status" label="状态">
            <Select placeholder="请选择状态" allowClear>
              <Select.Option value="active">已激活</Select.Option>
              <Select.Option value="inactive">已禁用</Select.Option>
              <Select.Option value="pending">待审核</Select.Option>
            </Select>
          </Form.Item>
        </Col>
        <Col xs={24} sm={12} md={8} lg={6}>
          <Form.Item label=" ">
            <Space>
              <Button type="primary" htmlType="submit" icon={<SearchOutlined />}>
                搜索
              </Button>
              <Button onClick={handleReset} icon={<ReloadOutlined />}>
                重置
              </Button>
            </Space>
          </Form.Item>
        </Col>
      </Row>
    </Form>
  );
};
```

### 第六步：表单组件开发

**表单验证（utils/validation.ts）**
```typescript
import { z } from 'zod';

export const userSchema = z.object({
  name: z
    .string()
    .min(2, '姓名至少2个字符')
    .max(20, '姓名最多20个字符')
    .regex(/^[一-龥a-zA-Z0-9_]+$/, '姓名只能包含中文、字母、数字和下划线'),

  email: z
    .string()
    .email('请输入正确的邮箱格式')
    .min(1, '邮箱不能为空'),

  phone: z
    .string()
    .regex(/^1[3-9]\d{9}$/, '请输入正确的手机号格式')
    .optional()
    .or(z.literal('')),

  role: z
    .enum(['admin', 'user', 'guest'], {
      errorMap: () => ({ message: '请选择有效的角色' }),
    }),

  department: z
    .string()
    .max(50, '部门名称最多50个字符')
    .optional()
    .or(z.literal('')),

  password: z
    .string()
    .min(6, '密码至少6位')
    .max(20, '密码最多20位')
    .regex(/^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)[a-zA-Z\d]+$/, '密码必须包含大小写字母和数字'),
});

export type UserFormData = z.infer<typeof userSchema>;
```

**UserForm组件（components/UserForm/UserForm.tsx）**
```typescript
import { Form, Input, Select, Button, Row, Col, message } from 'antd';
import { useForm, Controller } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { userSchema, type UserFormData } from '@/utils/validation';
import { userApi } from '@/api/user';
import type { User } from '@/types/user';

interface UserFormProps {
  initialData?: Partial<User>;
  onSubmitSuccess?: () => void;
  onCancel?: () => void;
}

export const UserForm = ({
  initialData,
  onSubmitSuccess,
  onCancel,
}: UserFormProps) => {
  const {
    control,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<UserFormData>({
    resolver: zodResolver(userSchema),
    defaultValues: {
      name: initialData?.name || '',
      email: initialData?.email || '',
      phone: initialData?.phone || '',
      role: (initialData?.role as 'admin' | 'user' | 'guest') || 'user',
      department: initialData?.department || '',
      password: '',
    },
  });

  const onSubmit = async (data: UserFormData) => {
    try {
      if (initialData?.id) {
        await userApi.updateUser(initialData.id, data);
        message.success('用户更新成功');
      } else {
        await userApi.createUser(data);
        message.success('用户创建成功');
      }
      onSubmitSuccess?.();
    } catch (error) {
      message.error(initialData?.id ? '用户更新失败' : '用户创建失败');
      throw error;
    }
  };

  return (
    <Form
      layout="vertical"
      onFinish={handleSubmit(onSubmit)}
    >
      <Row gutter={16}>
        <Col xs={24} sm={12}>
          <Form.Item
            label="姓名"
            validateStatus={errors.name ? 'error' : ''}
            help={errors.name?.message}
          >
            <Controller
              name="name"
              control={control}
              render={({ field }) => <Input {...field} placeholder="请输入姓名" />}
            />
          </Form.Item>
        </Col>

        <Col xs={24} sm={12}>
          <Form.Item
            label="邮箱"
            validateStatus={errors.email ? 'error' : ''}
            help={errors.email?.message}
          >
            <Controller
              name="email"
              control={control}
              render={({ field }) => (
                <Input
                  {...field}
                  placeholder="请输入邮箱"
                  disabled={!!initialData?.id}
                />
              )}
            />
          </Form.Item>
        </Col>

        <Col xs={24} sm={12}>
          <Form.Item
            label="手机号"
            validateStatus={errors.phone ? 'error' : ''}
            help={errors.phone?.message}
          >
            <Controller
              name="phone"
              control={control}
              render={({ field }) => <Input {...field} placeholder="请输入手机号" />}
            />
          </Form.Item>
        </Col>

        <Col xs={24} sm={12}>
          <Form.Item
            label="角色"
            validateStatus={errors.role ? 'error' : ''}
            help={errors.role?.message}
          >
            <Controller
              name="role"
              control={control}
              render={({ field }) => (
                <Select {...field}>
                  <Select.Option value="admin">管理员</Select.Option>
                  <Select.Option value="user">普通用户</Select.Option>
                  <Select.Option value="guest">访客</Select.Option>
                </Select>
              )}
            />
          </Form.Item>
        </Col>

        <Col xs={24} sm={12}>
          <Form.Item label="部门">
            <Controller
              name="department"
              control={control}
              render={({ field }) => <Input {...field} placeholder="请输入部门" />}
            />
          </Form.Item>
        </Col>

        {!initialData?.id && (
          <Col xs={24} sm={12}>
            <Form.Item
              label="密码"
              validateStatus={errors.password ? 'error' : ''}
              help={errors.password?.message}
            >
              <Controller
                name="password"
                control={control}
                render={({ field }) => (
                  <Input.Password {...field} placeholder="请输入密码" />
                )}
              />
            </Form.Item>
          </Col>
        )}
      </Row>

      <Form.Item>
        <Space>
          <Button type="primary" htmlType="submit" loading={isSubmitting}>
            {initialData?.id ? '更新' : '创建'}
          </Button>
          <Button onClick={onCancel}>取消</Button>
        </Space>
      </Form.Item>
    </Form>
  );
};
```

### 第七步：页面开发

**UserListPage页面（pages/UserListPage.tsx）**
```typescript
import { useEffect } from 'react';
import { Space, Button, message, Modal } from 'antd';
import { PlusOutlined, DeleteOutlined, ExportOutlined } from '@ant-design/icons';
import { useNavigate } from 'react-router-dom';
import { UserTable } from '@/components/UserTable';
import { UserSearch } from '@/components/UserSearch';
import { UserForm } from '@/components/UserForm';
import { UserModal } from '@/components/UserModal';
import { useUserStore } from '@/hooks/useUserStore';
import { userApi } from '@/api/user';
import type { User } from '@/types/user';

export const UserListPage = () => {
  const navigate = useNavigate();
  const {
    users,
    loading,
    pagination,
    selectedUsers,
    fetchUsers,
    deleteUser,
    batchDeleteUsers,
  } = useUserStore();

  useEffect(() => {
    fetchUsers();
  }, []);

  const handleCreate = () => {
    UserModal.show({
      title: '创建用户',
      content: <UserForm onSubmitSuccess={fetchUsers} />,
    });
  };

  const handleEdit = (user: User) => {
    navigate(`/users/${user.id}/edit`);
  };

  const handleDelete = (user: User) => {
    Modal.confirm({
      title: '确认删除',
      content: `确定要删除用户 ${user.name} 吗？`,
      onOk: async () => {
        try {
          await deleteUser(user.id);
          message.success('删除成功');
        } catch (error) {
          message.error('删除失败');
        }
      },
    });
  };

  const handleBatchDelete = async () => {
    if (selectedUsers.length === 0) {
      message.warning('请先选择要删除的用户');
      return;
    }

    Modal.confirm({
      title: '批量删除',
      content: `确定要删除选中的 ${selectedUsers.length} 个用户吗？`,
      onOk: async () => {
        try {
          await batchDeleteUsers(selectedUsers);
          message.success('批量删除成功');
        } catch (error) {
          message.error('批量删除失败');
        }
      },
    });
  };

  const handleExport = async () => {
    try {
      const blob = await userApi.exportUsers({});
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `users_${new Date().toISOString().split('T')[0]}.xlsx`;
      a.click();
      window.URL.revokeObjectURL(url);
      message.success('导出成功');
    } catch (error) {
      message.error('导出失败');
    }
  };

  return (
    <div className="user-list-page">
      <div className="page-header">
        <h1>用户管理</h1>
        <Space>
          <Button
            type="primary"
            icon={<PlusOutlined />}
            onClick={handleCreate}
          >
            新建用户
          </Button>
          {selectedUsers.length > 0 && (
            <Button danger icon={<DeleteOutlined />} onClick={handleBatchDelete}>
              批量删除 ({selectedUsers.length})
            </Button>
          )}
          <Button icon={<ExportOutlined />} onClick={handleExport}>
            导出
          </Button>
        </Space>
      </div>

      <div className="search-section">
        <UserSearch />
      </div>

      <div className="table-section">
        <UserTable
          onEdit={handleEdit}
          onDelete={handleDelete}
        />
      </div>
    </div>
  );
};
```

### 第八步：路由配置

**路由配置（routes/index.tsx）**
```typescript
import { createBrowserRouter, Navigate } from 'react-router-dom';
import { lazy, Suspense } from 'react';
import Layout from '@/components/Layout/Layout';

// 懒加载页面
const LoginPage = lazy(() => import('@/pages/LoginPage'));
const DashboardPage = lazy(() => import('@/pages/DashboardPage'));
const UserListPage = lazy(() => import('@/pages/UserListPage'));
const UserFormPage = lazy(() => import('@/pages/UserFormPage'));
const NotFoundPage = lazy(() => import('@/pages/NotFoundPage'));

// 加载中组件
import { Spin } from 'antd';
const Loading = () => (
  <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100vh' }}>
    <Spin size="large" />
  </div>
);

export const router = createBrowserRouter([
  {
    path: '/login',
    element: (
      <Suspense fallback={<Loading />}>
        <LoginPage />
      </Suspense>
    ),
  },
  {
    path: '/',
    element: (
      <Suspense fallback={<Loading />}>
        <Layout />
      </Suspense>
    ),
    children: [
      {
        index: true,
        element: <Navigate to="/dashboard" replace />,
      },
      {
        path: 'dashboard',
        element: (
          <Suspense fallback={<Loading />}>
            <DashboardPage />
          </Suspense>
        ),
      },
      {
        path: 'users',
        children: [
          {
            index: true,
            element: (
              <Suspense fallback={<Loading />}>
                <UserListPage />
              </Suspense>
            ),
          },
          {
            path: 'new',
            element: (
              <Suspense fallback={<Loading />}>
                <UserFormPage />
              </Suspense>
            ),
          },
          {
            path: ':id/edit',
            element: (
              <Suspense fallback={<Loading />}>
                <UserFormPage />
              </Suspense>
            ),
          },
        ],
      },
    ],
  },
  {
    path: '*',
    element: (
      <Suspense fallback={<Loading />}>
        <NotFoundPage />
      </Suspense>
    ),
  },
]);
```

### 第九步：性能优化

**代码分割与懒加载**
```typescript
// 页面级懒加载已配置
// 组件级懒加载示例
import { lazy, Suspense } from 'react';

const HeavyChart = lazy(() => import('@/components/HeavyChart'));

const Dashboard = () => {
  const [showChart, setShowChart] = useState(false);

  return (
    <div>
      <button onClick={() => setShowChart(true)}>显示图表</button>
      {showChart && (
        <Suspense fallback={<div>图表加载中...</div>}>
          <HeavyChart />
        </Suspense>
      )}
    </div>
  );
};
```

**虚拟滚动优化（大数据列表）**
```typescript
import { FixedSizeList as List } from 'react-window';
import { memo } from 'react';

const Row = memo(({ index, style, data }: any) => {
  const user = data[index];
  return (
    <div style={style} className="user-row">
      <div>{user.name}</div>
      <div>{user.email}</div>
    </div>
  );
});

Row.displayName = 'UserRow';

export const VirtualUserList = ({ users }: { users: User[] }) => (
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
```

### 第十步：测试覆盖

**单元测试（components/UserTable/UserTable.test.tsx）**
```typescript
import { describe, it, expect } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import { UserTable } from './UserTable';
import { useUserStore } from '@/hooks/useUserStore';

vi.mock('@/hooks/useUserStore');

describe('UserTable', () => {
  it('should render user table', async () => {
    const mockUsers = [
      { id: '1', name: '张三', email: 'zhangsan@example.com', role: 'admin', status: 'active', createTime: new Date().toISOString() },
    ];

    (useUserStore as any).mockReturnValue({
      users: mockUsers,
      loading: false,
      pagination: { current: 1, pageSize: 20, total: 1 },
      selectedUsers: [],
      fetchUsers: vi.fn(),
      setPagination: vi.fn(),
      setSelectedUsers: vi.fn(),
    });

    render(<UserTable />);

    await waitFor(() => {
      expect(screen.getByText('张三')).toBeInTheDocument();
      expect(screen.getByText('zhangsan@example.com')).toBeInTheDocument();
    });
  });
});
```

**E2E测试（tests/user-flow.spec.ts）**
```typescript
import { test, expect } from '@playwright/test';

test.describe('User Management', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');
    await page.fill('input[name="email"]', 'admin@example.com');
    await page.fill('input[name="password"]', 'password123');
    await page.click('button[type="submit"]');
    await page.waitForURL('/dashboard');
  });

  test('should create new user', async ({ page }) => {
    await page.click('nav a[href="/users"]');
    await page.click('button:has-text("新建用户")');

    await page.fill('input[name="name"]', '测试用户');
    await page.fill('input[name="email"]', 'test@example.com');
    await page.selectOption('select[name="role"]', 'admin');

    await page.click('button[type="submit"]');

    await expect(page.locator('.toast-success')).toContainText('创建成功');
  });
});
```

---

## Skill执行流程总结

### 典型对话流程

**用户**："我需要开发一个用户管理系统，包含增删改查功能"

**Skill**："好的！我将帮您开发完整的用户管理系统。让我先了解一些细节："

**问题收集阶段**：
1. 技术栈偏好？（React/Vue/原生）
2. UI组件库？（Ant Design/Element Plus/自定义）
3. 数据量？（影响分页/虚拟滚动）
4. 认证方式？（JWT/OAuth）
5. 部署环境？（Docker/Vercel/自有服务器）

**开发流程**：
1. 项目初始化（Vite + 技术栈）
2. API层设计（Axios配置、接口封装）
3. 类型定义（TypeScript）
4. 状态管理（Zustand/Pinia）
5. 基础组件开发（表格、表单、搜索）
6. 页面开发（列表页、表单页）
7. 路由配置（React Router/Vue Router）
8. 性能优化（代码分割、虚拟滚动）
9. 测试覆盖（单元测试、E2E测试）
10. 部署文档（Docker、CI/CD）

**交付物**：
- 完整的前端项目代码
- API接口文档
- 组件说明文档
- 部署配置文档

### 触发关键词
- "开发[功能]页面"
- "实现[组件]组件"
- "搭建[技术栈]项目"
- "前端开发方案"
- "React/Vue项目"
- "前端代码实现"

### 典型代码输出格式

**组件代码**
```typescript
// 描述：xxx组件
import React from 'react';
import styles from './Component.module.css';

interface Props { /* ... */ }

export const Component = ({ prop }: Props) => {
  // 实现逻辑
  return <div className={styles.root}>...</div>;
};

// 使用示例
<Component prop="value" />
```

**API代码**
```typescript
// 描述：xxx接口
export const api = {
  getList: (params) => http.get('/xxx/list', { params }),
  create: (data) => http.post('/xxx', data),
  update: (id, data) => http.put(`/xxx/${id}`, data),
  delete: (id) => http.delete(`/xxx/${id}`),
};
```

**文档格式**
```markdown
# xxx组件文档

## 概述
...

## API
...

## 示例
```tsx
<Component prop="value" />
```

## 注意事项
...
```

最终交付一套完整、可运行、遵循最佳实践的前端代码！
