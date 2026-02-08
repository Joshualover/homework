# 前端工程化与性能优化

## 一、工程化最佳实践

### 1.1 项目结构规范

**最佳实践**
```
project-name/
├── public/                          # 静态资源
│   ├── index.html
│   ├── favicon.ico
│   └── assets/
├── src/
│   ├── assets/                      # 源代码资源
│   │   ├── images/
│   │   ├── icons/
│   │   └── styles/
│   ├── api/                         # API接口
│   │   ├── index.ts
│   │   ├── auth.ts
│   │   └── user.ts
│   ├── components/                  # 组件
│   │   ├── common/                  # 通用组件
│   │   └── business/                # 业务组件
│   ├── hooks/                       # 自定义Hook
│   ├── pages/                       # 页面
│   ├── stores/                      # 状态管理
│   ├── types/                       # TypeScript类型
│   ├── utils/                       # 工具函数
│   ├── App.tsx                      # 根组件
│   ├── main.tsx                     # 入口文件
│   └── index.css                    # 全局样式
├── .env.development                 # 开发环境变量
├── .env.production                  # 生产环境变量
├── .eslintrc.js                     # ESLint配置
├── .gitignore
├── package.json
├── README.md
├── tsconfig.json                    # TypeScript配置
└── vite.config.ts                   # Vite配置
```

### 1.2 代码规范

**ESLint配置**
```javascript
// .eslintrc.js
module.exports = {
  env: {
    browser: true,
    es2021: true,
  },
  extends: [
    'eslint:recommended',
    'plugin:@typescript-eslint/recommended',
    'plugin:react/recommended',
    'plugin:react-hooks/recommended',
    'plugin:jsx-a11y/recommended',
  ],
  parser: '@typescript-eslint/parser',
  parserOptions: {
    ecmaFeatures: {
      jsx: true,
    },
    ecmaVersion: 'latest',
    sourceType: 'module',
  },
  plugins: [
    'react',
    '@typescript-eslint',
    'jsx-a11y',
  ],
  rules: {
    'react/react-in-jsx-scope': 'off',
    'react/prop-types': 'off',
    '@typescript-eslint/explicit-module-boundary-types': 'off',
    '@typescript-eslint/no-explicit-any': 'warn',
    '@typescript-eslint/no-unused-vars': ['error', { argsIgnorePattern: '^_' }],
  },
  settings: {
    react: {
      version: 'detect',
    },
  },
};
```

**Prettier配置**
```javascript
// .prettierrc.js
module.exports = {
  singleQuote: true,
  trailingComma: 'es5',
  tabWidth: 2,
  semi: true,
  printWidth: 100,
  arrowParens: 'always',
};
```

**代码提交规范（Husky + lint-staged）**
```json
{
  "scripts": {
    "prepare": "husky install",
    "lint": "eslint src --ext .ts,.tsx",
    "lint:fix": "eslint src --ext .ts,.tsx --fix",
    "format": "prettier --write 'src/**/*.{ts,tsx,js,jsx,css,scss,md}'"
  },
  "lint-staged": {
    "*.{ts,tsx}": [
      "eslint --fix",
      "prettier --write"
    ],
    "*.{css,scss}": [
      "prettier --write"
    ]
  }
}
```

### 1.3 TypeScript配置

**tsconfig.json**
```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true,
    "esModuleInterop": true,
    "forceConsistentCasingInFileNames": true,
    "baseUrl": ".",
    "paths": {
      "@/*": ["src/*"]
    }
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}
```

## 二、构建配置

### 2.1 Vite配置（推荐）

**vite.config.ts**
```typescript
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],

  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },

  css: {
    modules: {
      localsConvention: 'camelCase',
      scopeBehaviour: 'local',
      generateScopedName: '[name]__[local]___[hash:base64:5]',
    },
    preprocessorOptions: {
      scss: {
        additionalData: `@import "@/assets/styles/variables.scss";`,
      },
    },
  },

  build: {
    target: 'es2015',
    outDir: 'dist',
    assetsDir: 'assets',
    assetsInlineLimit: 4096,
    cssCodeSplit: true,
    sourcemap: false,
    rollupOptions: {
      output: {
        manualChunks: {
          vendor: ['react', 'react-dom', 'react-router-dom'],
          ui: ['antd', 'antd-style'],
        },
        chunkFileNames: 'js/[name]-[hash].js',
        entryFileNames: 'js/[name]-[hash].js',
        assetFileNames: '[ext]/[name]-[hash].[ext]',
      },
    },
  },

  server: {
    port: 3000,
    proxy: {
      '/api': {
        target: 'http://localhost:8080',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
    },
  },
});
```

### 2.2 Webpack配置

**webpack.config.js**
```javascript
const path = require('path');
const HtmlWebpackPlugin = require('html-webpack-plugin');
const MiniCssExtractPlugin = require('mini-css-extract-plugin');
const { BundleAnalyzerPlugin } = require('webpack-bundle-analyzer');

module.exports = (env, argv) => {
  const isProduction = argv.mode === 'production';

  return {
    mode: argv.mode || 'development',
    entry: './src/index.tsx',
    output: {
      path: path.resolve(__dirname, 'dist'),
      filename: isProduction ? 'js/[name].[contenthash].js' : 'js/[name].js',
      chunkFilename: isProduction ? 'js/[name].[contenthash].js' : 'js/[name].js',
      clean: true,
      publicPath: '/',
    },

    resolve: {
      extensions: ['.ts', '.tsx', '.js', '.jsx'],
      alias: {
        '@': path.resolve(__dirname, './src'),
      },
    },

    module: {
      rules: [
        {
          test: /\.(ts|tsx)$/,
          use: 'ts-loader',
          exclude: /node_modules/,
        },
        {
          test: /\.(css|scss)$/,
          use: [
            isProduction ? MiniCssExtractPlugin.loader : 'style-loader',
            {
              loader: 'css-loader',
              options: {
                modules: {
                  localIdentName: isProduction
                    ? '[hash:base64:5]'
                    : '[name]__[local]___[hash:base64:5]',
                },
              },
            },
            'postcss-loader',
            'sass-loader',
          ],
        },
        {
          test: /\.(png|jpe?g|gif|svg)$/,
          type: 'asset',
          parser: {
            dataUrlCondition: {
              maxSize: 8192,
            },
          },
          generator: {
            filename: 'images/[name].[contenthash][ext]',
          },
        },
      ],
    },

    plugins: [
      new HtmlWebpackPlugin({
        template: './public/index.html',
        inject: true,
        minify: isProduction,
      }),
      ...(isProduction
        ? [
            new MiniCssExtractPlugin({
              filename: 'css/[name].[contenthash].css',
              chunkFilename: 'css/[name].[contenthash].css',
            }),
          ]
        : []),
      ...(env.analyze ? [new BundleAnalyzerPlugin()] : []),
    ],

    optimization: {
      splitChunks: {
        chunks: 'all',
        cacheGroups: {
          vendor: {
            test: /[\\/]node_modules[\\/]/,
            name: 'vendors',
            priority: 10,
          },
          common: {
            minChunks: 2,
            priority: 5,
            reuseExistingChunk: true,
          },
        },
      },
    },

    devtool: isProduction ? 'source-map' : 'eval-cheap-module-source-map',

    devServer: {
      port: 3000,
      hot: true,
      open: true,
      historyApiFallback: true,
      proxy: {
        '/api': {
          target: 'http://localhost:8080',
          changeOrigin: true,
          pathRewrite: { '^/api': '' },
        },
      },
    },
  };
};
```

## 三、性能优化

### 3.1 代码分割

**路由代码分割**
```typescript
import { lazy, Suspense } from 'react';
import { BrowserRouter, Routes, Route } from 'react-router-dom';

// 懒加载页面
const HomePage = lazy(() => import('./pages/Home'));
const UserListPage = lazy(() => import('./pages/UserList'));
const UserFormPage = lazy(() => import('./pages/UserForm'));
const NotFoundPage = lazy(() => import('./pages/NotFound'));

// 加载中组件
const LoadingFallback = () => (
  <div className="loading">
    <div className="spinner" />
    加载中...
  </div>
);

// 路由配置
const AppRoutes = () => (
  <BrowserRouter>
    <Suspense fallback={<LoadingFallback />}>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/users" element={<UserListPage />} />
        <Route path="/users/new" element={<UserFormPage />} />
        <Route path="/users/:id/edit" element={<UserFormPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Routes>
    </Suspense>
  </BrowserRouter>
);
```

**组件级懒加载**
```typescript
import { lazy, Suspense } from 'react';

// 重量级的组件懒加载
const HeavyChart = lazy(() => import('./components/HeavyChart'));
const DataVisualization = lazy(() => import('./components/DataVisualization'));

const Dashboard = () => {
  const [showChart, setShowChart] = useState(false);

  return (
    <div className="dashboard">
      <button onClick={() => setShowChart(true)}>
        显示图表
      </button>

      {showChart && (
        <Suspense fallback={<div>图表加载中...</div>}>
          <HeavyChart />
          <DataVisualization />
        </Suspense>
      )}
    </div>
  );
};
```

### 3.2 资源优化

**图片优化**
```typescript
// 使用图片组件
import { Image } from './components/Image';

const ProductCard = ({ product }) => (
  <div className="product-card">
    <Image
      src={product.image}
      alt={product.name}
      width={300}
      height={300}
      placeholder="blur"
      sizes="(max-width: 768px) 100vw, 300px"
    />
    <h3>{product.name}</h3>
    <p>{product.description}</p>
  </div>
);

// Image组件实现
export const Image = ({
  src,
  alt,
  width,
  height,
  placeholder = 'blur',
  sizes = '100vw',
}: ImageProps) => {
  const imgRef = useRef<HTMLImageElement>(null);
  const [loaded, setLoaded] = useState(false);
  const [inView, setInView] = useState(false);

  useEffect(() => {
    const img = imgRef.current;
    if (!img) return;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setInView(true);
            observer.unobserve(entry.target);
          }
        });
      },
      { rootMargin: '100px' }
    );

    observer.observe(img);

    return () => observer.disconnect();
  }, []);

  return (
    <div className="image-container">
      {!loaded && placeholder === 'blur' && (
        <div className="image-placeholder" style={{ width, height }} />
      )}

      {inView && (
        <img
          ref={imgRef}
          src={src}
          alt={alt}
          width={width}
          height={height}
          loading="lazy"
          onLoad={() => setLoaded(true)}
          className={classNames('image', { 'image--loaded': loaded })}
          sizes={sizes}
        />
      )}
    </div>
  );
};
```

**字体优化**
```html
<!-- 预加载关键字体 -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link
  rel="preload"
  href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"
  as="style"
  onload="this.onload=null;this.rel='stylesheet'"
>

<!-- font-display: swap -->
<style>
  @font-face {
    font-family: 'Inter';
    font-style: normal;
    font-weight: 400;
    src: url('./fonts/Inter-Regular.woff2') format('woff2');
    font-display: swap;
  }
</style>
```

### 3.3 React性能优化

**Memoization**
```typescript
import { memo, useMemo, useCallback } from 'react';

// 组件memo
interface UserListProps {
  users: User[];
  onSelect: (user: User) => void;
}

export const UserList = memo(function UserList({
  users,
  onSelect,
}: UserListProps) {
  console.log('UserList render');

  return (
    <ul className="user-list">
      {users.map((user) => (
        <UserItem key={user.id} user={user} onSelect={onSelect} />
      ))}
    </ul>
  );
});

// 使用useMemo计算值
const UserStats = ({ users }: { users: User[] }) => {
  const stats = useMemo(() => {
    const total = users.length;
    const active = users.filter(u => u.active).length;
    const inactive = total - active;

    return { total, active, inactive };
  }, [users]);

  return (
    <div className="stats">
      <div>Total: {stats.total}</div>
      <div>Active: {stats.active}</div>
      <div>Inactive: {stats.inactive}</div>
    </div>
  );
};

// 使用useCallback缓存函数
const UserForm = ({ onSubmit }: { onSubmit: (data: FormData) => void }) => {
  const [formData, setFormData] = useState<FormData>({ name: '', email: '' });

  const handleSubmit = useCallback(() => {
    onSubmit(formData);
  }, [onSubmit, formData]);

  return (
    <form onSubmit={handleSubmit}>
      {/* form fields */}
      <button type="submit">Submit</button>
    </form>
  );
};
```

**虚拟滚动**
```typescript
import { FixedSizeList as List, ListChildComponentProps } from 'react-window';

interface VirtualListProps<T> {
  items: T[];
  itemHeight: number;
  renderItem: (item: T, index: number) => React.ReactNode;
}

function VirtualList<T>({ items, itemHeight, renderItem }: VirtualListProps<T>) {
  const Row = ({ index, style }: ListChildComponentProps) => (
    <div style={style}>
      {renderItem(items[index], index)}
    </div>
  );

  return (
    <List
      height={600}
      itemCount={items.length}
      itemSize={itemHeight}
      width="100%"
    >
      {Row}
    </List>
  );
}

// 使用
const HugeList = () => {
  const items = useMemo(() => Array.from({ length: 10000 }, (_, i) => ({
    id: i,
    name: `Item ${i}`,
  })), []);

  return (
    <VirtualList
      items={items}
      itemHeight={48}
      renderItem={(item, index) => (
        <div key={item.id} className="list-item">
          {item.name}
        </div>
      )}
    />
  );
};
```

**避免不必要的重新渲染**
```typescript
// 错误：在渲染中创建新数组
function Component({ users }: { users: User[] }) {
  const filteredUsers = users.filter(u => u.active); // 每次渲染都创建新数组

  return (
    <ul>
      {filteredUsers.map(user => <li key={user.id}>{user.name}</li>)}
    </ul>
  );
}

// 正确：使用useMemo缓存
function Component({ users }: { users: User[] }) {
  const filteredUsers = useMemo(() => {
    return users.filter(u => u.active);
  }, [users]);

  return (
    <ul>
      {filteredUsers.map(user => <li key={user.id}>{user.name}</li>)}
    </ul>
  );
}

// 或者：在父组件过滤
function Parent() {
  const [users, setUsers] = useState<User[]>([]);
  const activeUsers = useMemo(() => users.filter(u => u.active), [users]);

  return <Component users={activeUsers} />;
}
```

### 3.4 性能监控

**Web Vitals**
```typescript
// utils/measureWebVitals.ts
export const measureWebVitals = () => {
  // Cumulative Layout Shift (CLS)
  let clsValue = 0;
  let clsEntries: any[] = [];

  new PerformanceObserver((entryList) => {
    for (const entry of entryList.getEntries()) {
      if (!entry.hadRecentInput) {
        clsValue += entry.value;
        clsEntries.push(entry);
      }
    }

    console.log('CLS:', clsValue);

    // 上报到分析服务
    if (clsValue > 0.1) {
      sendToAnalytics('CLS', clsValue);
    }
  }).observe({ type: 'layout-shift', buffered: true });

  // Largest Contentful Paint (LCP)
  new PerformanceObserver((entryList) => {
    const entries = entryList.getEntries();
    const lastEntry = entries[entries.length - 1] as any;

    console.log('LCP:', lastEntry.startTime);

    if (lastEntry.startTime > 2500) {
      sendToAnalytics('LCP', lastEntry.startTime);
    }
  }).observe({ type: 'largest-contentful-paint', buffered: true });

  // First Input Delay (FID)
  new PerformanceObserver((entryList) => {
    const fidEntry = entryList.getEntries()[0] as any;

    console.log('FID:', fidEntry.processingStart - fidEntry.startTime);

    if (fidEntry.processingStart - fidEntry.startTime > 100) {
      sendToAnalytics('FID', fidEntry.processingStart - fidEntry.startTime);
    }
  }).observe({ type: 'first-input', buffered: true });
};

// 在应用入口调用
import { measureWebVitals } from '@/utils/measureWebVitals';

if (process.env.NODE_ENV === 'production') {
  measureWebVitals();
}
```

**错误监控**
```typescript
// utils/errorTracking.ts
export const initErrorTracking = () => {
  // 捕获未处理的Promise拒绝
  window.addEventListener('unhandledrejection', (event) => {
    console.error('Unhandled promise rejection:', event.reason);

    sendToAnalytics('error', {
      type: 'unhandledrejection',
      message: event.reason?.message || String(event.reason),
      stack: event.reason?.stack,
    });
  });

  // 捕获JavaScript错误
  window.addEventListener('error', (event) => {
    console.error('JavaScript error:', event.error);

    sendToAnalytics('error', {
      type: 'javascript',
      message: event.message,
      filename: event.filename,
      lineno: event.lineno,
      colno: event.colno,
      error: event.error?.stack,
    });
  });

  // 捕获React错误
  export const ErrorBoundary = ({ children }: { children: React.ReactNode }) => {
    const [hasError, setHasError] = useState(false);

    useEffect(() => {
      const errorHandler = (event: ErrorEvent) => {
        setHasError(true);
        sendToAnalytics('error', {
          type: 'react',
          message: event.message,
          stack: event.error?.stack,
        });
      };

      window.addEventListener('error', errorHandler);
      return () => window.removeEventListener('error', errorHandler);
    }, []);

    if (hasError) {
      return <div>出错了，请刷新页面</div>;
    }

    return children;
  };
};
```

## 四、测试策略

### 4.1 测试金字塔

```
端到端测试 (E2E)
  └─ 数量少，运行慢，覆盖核心流程

集成测试 (Integration)
  └─ 数量中等，运行中等，覆盖组件交互

单元测试 (Unit)
  └─ 数量多，运行快，覆盖函数逻辑
```

### 4.2 单元测试

**测试工具**
- **Vitest** - 测试运行器
- **Testing Library** - 组件测试
- **@testing-library/jest-dom** - 自定义匹配器

**测试文件命名**
- 与源文件同名，添加`.test`后缀
- `Button.tsx` -> `Button.test.tsx`

**测试覆盖率标准**
- 语句覆盖率（Statements）：≥ 80%
- 分支覆盖率（Branches）：≥ 80%
- 函数覆盖率（Functions）：≥ 80%
- 行覆盖率（Lines）：≥ 80%

**示例**
```typescript
// __tests__/utils/formatDate.test.ts
import { describe, it, expect } from 'vitest';
import { formatDate } from '@/utils/formatDate';

describe('formatDate', () => {
  it('should format date correctly', () => {
    const date = new Date('2023-01-01');
    expect(formatDate(date)).toBe('2023-01-01');
  });

  it('should handle invalid date', () => {
    expect(formatDate(new Date('invalid'))).toBe('');
  });
});

// __tests__/components/Button.test.tsx
import { describe, it, expect, vi } from 'vitest';
import { render, screen, fireEvent } from '@testing-library/react';
import { Button } from '@/components/Button';

describe('Button', () => {
  it('should render with text', () => {
    render(<Button>Click me</Button>);
    expect(screen.getByText('Click me')).toBeInTheDocument();
  });

  it('should call onClick when clicked', () => {
    const handleClick = vi.fn();
    render(<Button onClick={handleClick}>Click</Button>);

    fireEvent.click(screen.getByRole('button'));
    expect(handleClick).toHaveBeenCalledTimes(1);
  });
});
```

### 4.3 集成测试

```typescript
// __tests__/integration/UserFlow.test.tsx
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { describe, it, expect } from 'vitest';
import { UserListPage } from '@/pages/UserListPage';
import { queryClient } from '@/utils/queryClient';

describe('User List Flow', () => {
  beforeEach(() => {
    queryClient.clear();
  });

  it('should display user list', async () => {
    render(<UserListPage />);

    // 等待加载完成
    await waitFor(() => {
      expect(screen.getByText('张三')).toBeInTheDocument();
    });

    // 验证列表显示
    expect(screen.getByText('张三')).toBeInTheDocument();
    expect(screen.getByText('李四')).toBeInTheDocument();
  });

  it('should search users', async () => {
    render(<UserListPage />);

    // 等待列表加载
    await waitFor(() => {
      expect(screen.getByText('张三')).toBeInTheDocument();
    });

    // 搜索
    fireEvent.change(screen.getByPlaceholderText('搜索...'), {
      target: { value: '张三' },
    });

    // 验证搜索结果
    await waitFor(() => {
      expect(screen.getByText('张三')).toBeInTheDocument();
      expect(screen.queryByText('李四')).not.toBeInTheDocument();
    });
  });

  it('should create new user', async () => {
    render(<UserListPage />);

    // 点击新建
    fireEvent.click(screen.getByText('新建用户'));

    // 填写表单
    fireEvent.change(screen.getByLabelText('姓名'), {
      target: { value: '王五' },
    });
    fireEvent.change(screen.getByLabelText('邮箱'), {
      target: { value: 'wangwu@example.com' },
    });

    // 提交
    fireEvent.click(screen.getByText('保存'));

    // 验证创建成功
    await waitFor(() => {
      expect(screen.getByText('用户创建成功')).toBeInTheDocument();
    });
  });
});
```

### 4.4 E2E测试

```typescript
// __tests__/e2e/userFlow.spec.ts
import { test, expect } from '@playwright/test';

test.describe('User Management Flow', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/login');

    // 登录
    await page.fill('input[name="email"]', 'admin@example.com');
    await page.fill('input[name="password"]', 'password123');
    await page.click('button[type="submit"]');

    // 等待跳转到仪表盘
    await page.waitForURL('/dashboard');
  });

  test('should create and edit user', async ({ page }) => {
    // 导航到用户列表
    await page.click('nav a[href="/users"]');
    await page.waitForURL('/users');

    // 点击新建
    await page.click('button:has-text("新建用户")');

    // 填写表单
    await page.fill('input[name="name"]', '测试用户');
    await page.fill('input[name="email"]', 'test@example.com');
    await page.selectOption('select[name="role"]', 'admin');

    // 提交
    await page.click('button:has-text("保存")');

    // 验证成功消息
    await expect(page.locator('.toast-success')).toContainText('创建成功');

    // 在列表中查找新建的用户
    await expect(page.locator('table')).toContainText('测试用户');

    // 点击编辑
    await page.click('tr:has-text("测试用户") button:has-text("编辑")');

    // 修改信息
    await page.fill('input[name="name"]', '修改后的用户');
    await page.click('button:has-text("更新")');

    // 验证更新成功
    await expect(page.locator('.toast-success')).toContainText('更新成功');
    await expect(page.locator('table')).toContainText('修改后的用户');
  });

  test('should search users', async ({ page }) => {
    // 已经登录，直奔用户列表
    await page.goto('/users');

    // 搜索
    await page.fill('input[placeholder="搜索..."]', 'admin');
    await page.keyboard.press('Enter');

    // 验证搜索结果
    await expect(page.locator('table tbody tr')).toHaveCount(1);
    await expect(page.locator('table')).toContainText('admin@example.com');
  });
});
```

## 五、部署与CI/CD

### 5.1 Docker部署

**Dockerfile**
```dockerfile
# 构建阶段
FROM node:18-alpine AS builder

WORKDIR /app

# 复制package文件
COPY package*.json ./

# 安装依赖
RUN npm ci --only=production

# 复制源代码
COPY . .

# 构建应用
RUN npm run build

# 运行阶段
FROM nginx:alpine

# 复制构建产物到nginx
COPY --from=builder /app/dist /usr/share/nginx/html

# 复制nginx配置
COPY nginx.conf /etc/nginx/conf.d/default.conf

# 容器启动时使用80端口
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

**nginx.conf**
```nginx
server {
    listen 80;
    server_name localhost;
    root /usr/share/nginx/html;
    index index.html;

    # 启用gzip压缩
    gzip on;
    gzip_types
        text/css
        text/javascript
        text/xml
        text/plain
        application/javascript
        application/x-javascript
        application/json
        application/xml
        application/rss+xml
        image/svg+xml;

    # 缓存静态资源
    location ~* \.(?:css|js|jpg|jpeg|gif|png|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # SPA路由：所有请求返回index.html
    location / {
        try_files $uri $uri/ /index.html;
        add_header Cache-Control "no-cache, no-store, must-revalidate";
    }
}
```

### 5.2 GitHub Actions CI/CD

```yaml
# .github/workflows/ci.yml
name: CI/CD

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Run linter
        run: npm run lint

      - name: Run tests
        run: npm run test:ci

      - name: Build
        run: npm run build

      - name: Upload coverage
        uses: codecov/codecov-action@v3

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'

    steps:
      - uses: actions/checkout@v3

      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
          cache: 'npm'

      - name: Install dependencies
        run: npm ci

      - name: Build
        run: npm run build

      - name: Deploy to Vercel
        uses: amondnet/vercel-action@v25
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
```

### 5.3 环境配置

**环境变量**
```bash
# .env.development
VITE_API_BASE_URL=http://localhost:8080/api
VITE_APP_ENV=development

# .env.production
VITE_API_BASE_URL=https://api.production.com
VITE_APP_ENV=production
VITE_APP_NAME=MyApp
```

**环境变量使用**
```typescript
const apiUrl = import.meta.env.VITE_API_BASE_URL;
const isDev = import.meta.env.DEV;
const isProd = import.meta.env.PROD;

export const apiClient = axios.create({
  baseURL: apiUrl,
  timeout: 30000,
});
```

**多环境部署**
```bash
# 开发环境
npm run build:dev
# 输出到 dist/ 目录，使用 .env.development

# 测试环境
npm run build:test
# 输出到 dist/ 目录，使用 .env.test

# 生产环境
npm run build:prod
# 输出到 dist/ 目录，使用 .env.production
```

**package.json配置**
```json
{
  "scripts": {
    "build": "tsc && vite build",
    "build:dev": "tsc && vite build --mode development",
    "build:test": "tsc && vite build --mode test",
    "build:prod": "tsc && vite build --mode production",
    "preview": "vite preview",
    "lint": "eslint src --ext .ts,.tsx",
    "lint:fix": "eslint src --ext .ts,.tsx --fix",
    "test": "vitest",
    "test:ci": "vitest --run",
    "test:e2e": "playwright test",
    "test:coverage": "vitest --run --coverage",
    "type-check": "tsc --noEmit"
  }
}
```
