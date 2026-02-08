# 测试工程师技能使用示例

## 示例1：Web应用功能测试计划

### 用户需求
"我需要为电商网站制定一个完整的功能测试计划，包含用户注册、商品浏览、购物车和支付流程。"

### 技能执行示例

#### 第一步：测试需求分析
我需要了解以下信息来制定测试计划：

1. **项目基本信息**
   - 电商网站类型（B2B/B2C）
   - 目标用户群体
   - 主要功能模块
   - 技术栈（前端/后端框架、数据库、第三方集成）

2. **测试范围定义**
   - 需要测试的核心功能
   - 测试优先级排序
   - 测试环境要求
   - 上线时间节点

#### 第二步：生成测试计划文档

**测试策略**：
- 采用V模型测试方法，从单元测试到系统测试逐层验证
- 优先级：核心业务流程 > 辅助功能 > 边缘场景
- 测试环境：开发环境、测试环境、预生产环境

**测试用例覆盖**：
- 用户注册模块：15个测试用例
- 商品浏览模块：20个测试用例
- 购物车功能：18个测试用例
- 支付流程：25个测试用例

**测试数据策略**：
- 创建测试用户账号池
- 准备商品测试数据
- 模拟支付测试环境

**预期输出**：
```
tests/
├── test_plan.md                 # 完整测试计划
├── test_cases/                  # 测试用例文档
│   ├── user_registration.md
│   ├── product_browsing.md
│   ├── shopping_cart.md
│   └── payment_flow.md
├── test_data/                   # 测试数据
│   ├── users.json
│   ├── products.json
│   └── orders.json
└── automation/                  # 自动化脚本
    ├── test_user_flow.py
    ├── test_cart_operations.py
    └── test_payment_integration.py
```

## 示例2：API接口功能测试设计

### 用户需求
"需要为RESTful API设计功能测试，包含用户认证接口、数据CRUD操作接口和文件上传接口。"

### 技能执行示例

#### 第一步：API测试策略分析
```python
# API测试框架选择：Python + pytest + requests
# 测试类型：功能测试、边界测试、异常测试、性能测试
# 测试工具：Postman/Newman + 自动化脚本
```

#### 第二步：API测试用例设计

**用户认证API测试用例**：
```python
# test_user_auth.py
import pytest
import requests
from test_data import valid_user, invalid_user

class TestUserAuthentication:

    @pytest.mark.positive
    def test_valid_login(self):
        """有效用户登录成功"""
        response = requests.post('/api/auth/login', json=valid_user)
        assert response.status_code == 200
        assert 'token' in response.json()
        assert response.json()['user']['email'] == valid_user['email']

    @pytest.mark.negative
    def test_invalid_credentials(self):
        """无效凭据登录失败"""
        response = requests.post('/api/auth/login', json=invalid_user)
        assert response.status_code == 401
        assert 'error' in response.json()

    @pytest.mark.boundary
    def test_token_expiration(self):
        """Token过期测试"""
        # 使用过期token访问受保护资源
        headers = {'Authorization': 'Bearer expired_token'}
        response = requests.get('/api/user/profile', headers=headers)
        assert response.status_code == 401
```

**数据CRUD操作测试用例**：
```python
# test_product_crud.py
class TestProductCRUD:

    def test_create_product(self, auth_headers):
        """创建产品"""
        product_data = {
            'name': '测试产品',
            'price': 99.99,
            'category': 'electronics',
            'description': '产品描述'
        }

        response = requests.post('/api/products',
                               json=product_data,
                               headers=auth_headers)
        assert response.status_code == 201

        created_product = response.json()
        assert created_product['name'] == product_data['name']
        assert created_product['price'] == product_data['price']
        assert 'id' in created_product

    def test_get_product(self, created_product_id):
        """获取产品详情"""
        response = requests.get(f'/api/products/{created_product_id}')
        assert response.status_code == 200
        assert response.json()['id'] == created_product_id

    def test_update_product(self, created_product_id, auth_headers):
        """更新产品信息"""
        update_data = {'price': 79.99}

        response = requests.put(f'/api/products/{created_product_id}',
                              json=update_data,
                              headers=auth_headers)
        assert response.status_code == 200
        assert response.json()['price'] == update_data['price']

    def test_delete_product(self, created_product_id, auth_headers):
        """删除产品"""
        response = requests.delete(f'/api/products/{created_product_id}',
                                 headers=auth_headers)
        assert response.status_code == 204

        # 验证产品已删除
        response = requests.get(f'/api/products/{created_product_id}')
        assert response.status_code == 404
```

#### 第三步：API测试配置文件
```python
# conftest.py
import pytest
import requests
from test_data import admin_credentials

@pytest.fixture(scope='session')
def base_url():
    return 'https://api.example.com'

@pytest.fixture(scope='session')
def auth_token(base_url):
    """获取认证token"""
    response = requests.post(f'{base_url}/api/auth/login',
                           json=admin_credentials)
    return response.json()['token']

@pytest.fixture
def auth_headers(auth_token):
    """认证headers"""
    return {
        'Authorization': f'Bearer {auth_token}',
        'Content-Type': 'application/json'
    }

@pytest.fixture
def created_product_id(base_url, auth_headers):
    """创建测试产品并返回ID"""
    product_data = {
        'name': '测试产品',
        'price': 99.99,
        'category': 'test'
    }

    response = requests.post(f'{base_url}/api/products',
                           json=product_data,
                           headers=auth_headers)
    product_id = response.json()['id']

    yield product_id  # 测试后清理

    # 清理测试数据
    requests.delete(f'{base_url}/api/products/{product_id}',
                   headers=auth_headers)
```

## 示例3：前端UI功能测试

### 用户需求
"需要为React应用编写UI功能测试，使用Cypress框架，测试用户交互和页面渲染。"

### 技能执行示例

#### 第一步：Cypress测试环境配置

**项目结构**：
```
cypress/
├── fixtures/          # 测试数据文件
│   ├── users.json
│   └── products.json
├── support/           # 自定义命令和工具函数
│   ├── commands.js
│   └── index.js
├── e2e/              # 端到端测试
│   ├── login.cy.js
│   ├── dashboard.cy.js
│   └── profile.cy.js
└── plugins/          # 插件配置
    └── index.js
```

**cypress.config.js 配置**：
```javascript
const { defineConfig } = require('cypress');

module.exports = defineConfig({
  e2e: {
    baseUrl: 'http://localhost:3000',
    supportFile: 'cypress/support/e2e.js',
    specPattern: 'cypress/e2e/**/*.cy.{js,jsx,ts,tsx}',
    viewportWidth: 1280,
    viewportHeight: 720,
    video: true,
    screenshotOnRunFailure: true,
    defaultCommandTimeout: 8000,
    requestTimeout: 8000,
    responseTimeout: 8000,
    env: {
      apiUrl: 'http://localhost:5000/api'
    }
  }
});
```

#### 第二步：自定义命令设置

**cypress/support/commands.js**：
```javascript
// 自定义登录命令
Cypress.Commands.add('login', (email, password) => {
  cy.session([email, password], () => {
    cy.visit('/login');
    cy.get('[data-testid=email]').type(email);
    cy.get('[data-testid=password]').type(password);
    cy.get('[data-testid=login-button]').click();
    cy.url().should('include', '/dashboard');
    cy.get('[data-testid=user-menu]').should('be.visible');
  });
});

// API请求命令
Cypress.Commands.add('apiRequest', (method, url, body = null) => {
  cy.request({
    method,
    url: `${Cypress.env('apiUrl')}${url}`,
    body,
    headers: {
      'Authorization': `Bearer ${window.localStorage.getItem('token')}`
    }
  });
});

// 表单填充命令
Cypress.Commands.add('fillForm', (formData) => {
  Object.entries(formData).forEach(([field, value]) => {
    cy.get(`[data-testid=${field}]`).clear().type(value);
  });
});
```

#### 第三步：UI测试用例编写

**登录功能测试**：
```javascript
// cypress/e2e/login.cy.js
describe('用户登录功能', () => {
  beforeEach(() => {
    cy.visit('/login');
  });

  it('应该显示登录页面元素', () => {
    cy.get('[data-testid=email]').should('be.visible');
    cy.get('[data-testid=password]').should('be.visible');
    cy.get('[data-testid=login-button]').should('be.visible');
    cy.get('[data-testid=forgot-password]').should('be.visible');
  });

  it('应该成功登录有效用户', () => {
    cy.get('[data-testid=email]').type('test@example.com');
    cy.get('[data-testid=password]').type('password123');
    cy.get('[data-testid=login-button]').click();

    cy.url().should('include', '/dashboard');
    cy.get('[data-testid=welcome-message]')
      .should('contain', '欢迎回来');
  });

  it('应该显示无效凭据错误', () => {
    cy.get('[data-testid=email]').type('invalid@example.com');
    cy.get('[data-testid=password]').type('wrongpassword');
    cy.get('[data-testid=login-button]').click();

    cy.get('[data-testid=error-message]')
      .should('be.visible')
      .and('contain', '邮箱或密码错误');
  });

  it('应该验证必填字段', () => {
    cy.get('[data-testid=login-button]').click();

    cy.get('[data-testid=email-error]')
      .should('be.visible')
      .and('contain', '请输入邮箱');
    cy.get('[data-testid=password-error]')
      .should('be.visible')
      .and('contain', '请输入密码');
  });
});
```

**仪表盘页面测试**：
```javascript
// cypress/e2e/dashboard.cy.js
describe('仪表盘功能', () => {
  beforeEach(() => {
    cy.login('test@example.com', 'password123');
    cy.visit('/dashboard');
  });

  it('应该显示仪表盘主要组件', () => {
    cy.get('[data-testid=stats-cards]').should('be.visible');
    cy.get('[data-testid=chart-container]').should('be.visible');
    cy.get('[data-testid=recent-activity]').should('be.visible');
    cy.get('[data-testid=quick-actions]').should('be.visible');
  });

  it('应该正确加载统计数据', () => {
    cy.get('[data-testid=total-users]').should('contain', /^\d+$/);
    cy.get('[data-testid=active-users]').should('contain', /^\d+$/);
    cy.get('[data-testid=revenue]').should('contain', /^\$\d+\.\d{2}$/);
  });

  it('应该响应用户交互', () => {
    // 点击刷新按钮
    cy.get('[data-testid=refresh-button]').click();
    cy.get('[data-testid=loading-spinner]').should('be.visible');

    // 切换时间范围
    cy.get('[data-testid=date-range-selector]').click();
    cy.get('[data-testid=last-7-days]').click();

    // 验证图表更新
    cy.get('[data-testid=chart-container]')
      .should('contain', '最近7天');
  });

  it('应该处理快速操作', () => {
    // 创建新用户
    cy.get('[data-testid=add-user-button]').click();
    cy.url().should('include', '/users/new');

    // 返回仪表盘
    cy.go('back');
    cy.get('[data-testid=view-reports]').click();
    cy.url().should('include', '/reports');
  });
});
```

## 示例4：测试报告生成和分析

### 用户需求
"需要生成详细的测试报告，包含测试覆盖率、缺陷分析和改进建议。"

### 技能执行示例

#### 第一步：配置测试报告生成

**pytest HTML报告配置**：
```bash
# 生成详细的HTML测试报告
pytest --html=reports/test-report.html --self-contained-html --cov=src --cov-report=html:reports/coverage

# 生成JUnit格式报告用于CI/CD集成
pytest --junitxml=reports/junit-report.xml --cov=src --cov-report=xml
```

**Jest测试报告配置**：
```javascript
// jest.config.js
module.exports = {
  collectCoverage: true,
  coverageDirectory: 'coverage',
  coverageReporters: ['text', 'lcov', 'html', 'json'],
  reporters: [
    'default',
    ['jest-html-reporters', {
      publicPath: './coverage',
      filename: 'report.html',
      expand: true
    }]
  ]
};
```

#### 第二步：测试报告分析脚本

```python
# scripts/test_report_analyzer.py
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

class TestReportAnalyzer:
    def __init__(self, coverage_file: str, junit_file: str):
        self.coverage_file = Path(coverage_file)
        self.junit_file = Path(junit_file)

    def analyze_coverage(self) -> Dict:
        """分析测试覆盖率"""
        with open(self.coverage_file) as f:
            coverage_data = json.load(f)

        total_lines = coverage_data['totals']['lines']['total']
        covered_lines = coverage_data['totals']['lines']['covered']
        coverage_percent = (covered_lines / total_lines) * 100

        return {
            'overall_coverage': coverage_percent,
            'total_files': len(coverage_data['files']),
            'uncovered_files': self._get_uncovered_files(coverage_data),
            'low_coverage_files': self._get_low_coverage_files(coverage_data)
        }

    def analyze_test_results(self) -> Dict:
        """分析JUnit测试结果"""
        tree = ET.parse(self.junit_file)
        root = tree.getroot()

        tests = int(root.attrib['tests'])
        failures = int(root.attrib['failures'])
        errors = int(root.attrib['errors'])
        skipped = int(root.attrib['skipped'])
        success_rate = ((tests - failures - errors) / tests) * 100

        return {
            'total_tests': tests,
            'passed_tests': tests - failures - errors - skipped,
            'failed_tests': failures,
            'error_tests': errors,
            'skipped_tests': skipped,
            'success_rate': success_rate,
            'test_duration': float(root.attrib['time'])
        }

    def generate_improvement_suggestions(self) -> List[str]:
        """生成改进建议"""
        coverage_analysis = self.analyze_coverage()
        test_results = self.analyze_test_results()

        suggestions = []

        if coverage_analysis['overall_coverage'] < 80:
            suggestions.append("测试覆盖率偏低，建议增加单元测试以提升到80%以上")

        if len(coverage_analysis['uncovered_files']) > 0:
            suggestions.append(f"发现{len(coverage_analysis['uncovered_files'])}个未覆盖的文件，请优先添加核心模块的测试")

        if test_results['success_rate'] < 95:
            suggestions.append("测试通过率偏低，请优先修复失败的测试用例")

        if test_results['failed_tests'] > 0:
            suggestions.append(f"存在{test_results['failed_tests']}个失败的测试，需要分析失败原因并修复")

        return suggestions

    def generate_html_report(self) -> str:
        """生成HTML格式的分析报告"""
        coverage_analysis = self.analyze_coverage()
        test_results = self.analyze_test_results()
        suggestions = self.generate_improvement_suggestions()

        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>测试报告分析</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background: #f5f5f5; padding: 20px; border-radius: 5px; }}
                .section {{ margin: 20px 0; padding: 15px; border: 1px solid #ddd; border-radius: 5px; }}
                .success {{ color: green; }}
                .warning {{ color: orange; }}
                .error {{ color: red; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>测试质量分析报告</h1>
                <p>生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>

            <div class="section">
                <h2>测试执行结果</h2>
                <p>总测试数: <strong>{test_results['total_tests']}</strong></p>
                <p>成功测试: <strong class="success">{test_results['passed_tests']}</strong></p>
                <p>失败测试: <strong class="error">{test_results['failed_tests']}</strong></p>
                <p>错误测试: <strong class="error">{test_results['error_tests']}</strong></p>
                <p>成功率: <strong>{test_results['success_rate']:.2f}%</strong></p>
                <p>执行时间: <strong>{test_results['test_duration']:.2f}秒</strong></p>
            </div>

            <div class="section">
                <h2>代码覆盖率</h2>
                <p>总体覆盖率: <strong>{coverage_analysis['overall_coverage']:.2f}%</strong></p>
                <p>覆盖文件数: <strong>{coverage_analysis['total_files']}</strong></p>
            </div>

            <div class="section">
                <h2>改进建议</h2>
                <ul>
                    {''.join(f'<li>{suggestion}</li>' for suggestion in suggestions)}
                </ul>
            </div>
        </body>
        </html>
        """

        return html_template

# 使用示例
if __name__ == "__main__":
    analyzer = TestReportAnalyzer('coverage/coverage.json', 'reports/junit-report.xml')

    # 生成分析报告
    html_report = analyzer.generate_html_report()

    # 保存报告
    with open('reports/test-analysis.html', 'w', encoding='utf-8') as f:
        f.write(html_report)

    print("测试报告分析完成！请查看 reports/test-analysis.html")
```

## 示例5：测试环境自动化配置

### 用户需求
"需要自动化搭建测试环境，包括数据库、Redis服务和应用程序部署。"

### 技能执行示例

#### 第一步：Docker Compose测试环境配置

```yaml
# docker-compose.test.yml
version: '3.8'

services:
  # 测试数据库
  test-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: testuser
      POSTGRES_PASSWORD: testpass
      POSTGRES_DB: testdb
    ports:
      - "5432:5432"
    volumes:
      - ./scripts/init-test-db.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U testuser -d testdb"]
      interval: 5s
      timeout: 5s
      retries: 5

  # Redis缓存服务
  test-redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    command: redis-server --appendonly yes
    volumes:
      - redis_data:/data
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 5s
      retries: 5

  # 测试应用
  test-app:
    build:
      context: .
      dockerfile: Dockerfile.test
    environment:
      - NODE_ENV=test
      - DATABASE_URL=postgresql://testuser:testpass@test-db:5432/testdb
      - REDIS_URL=redis://test-redis:6379
    ports:
      - "3000:3000"
    depends_on:
      test-db:
        condition: service_healthy
      test-redis:
        condition: service_healthy
    volumes:
      - ./tests:/app/tests
    command: npm run test:integration

  # 测试报告服务
  test-reports:
    image: nginx:alpine
    ports:
      - "8080:80"
    volumes:
      - ./coverage:/usr/share/nginx/html/coverage
      - ./reports:/usr/share/nginx/html/reports

volumes:
  redis_data:
```

#### 第二步：环境初始化脚本

```bash
#!/bin/bash
# scripts/setup-test-environment.sh

set -e

echo "🚀 开始配置测试环境..."

# 1. 创建必要的目录
mkdir -p coverage reports test-data logs

# 2. 检查Docker和Docker Compose
if ! command -v docker &> /dev/null; then
    echo "❌ Docker未安装，请先安装Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose未安装，请先安装Docker Compose"
    exit 1
fi

# 3. 拉取基础镜像
echo "📦 拉取测试环境镜像..."
docker pull postgres:15-alpine
docker pull redis:7-alpine
docker pull nginx:alpine

# 4. 构建测试应用镜像
echo "🔨 构建测试应用镜像..."
docker build -f Dockerfile.test -t test-app .

# 5. 初始化测试数据库
echo "🗄️ 初始化测试数据库..."
docker-compose -f docker-compose.test.yml up -d test-db

# 等待数据库启动
echo "⏳ 等待数据库启动..."
sleep 10

# 6. 运行数据库迁移
echo "🔄 运行数据库迁移..."
docker-compose -f docker-compose.test.yml exec test-db \
    psql -U testuser -d testdb -f /docker-entrypoint-initdb.d/init.sql

# 7. 启动完整的测试环境
echo "🌟 启动完整测试环境..."
docker-compose -f docker-compose.test.yml up -d

# 8. 等待服务健康检查
echo "🏥 等待服务健康检查..."
while ! curl -f http://localhost:3000/health > /dev/null 2>&1; do
    echo "等待应用启动..."
    sleep 5
done

echo "✅ 测试环境配置完成！"
echo "📊 测试报告地址: http://localhost:8080"
echo "🎯 应用地址: http://localhost:3000"
echo "🗄️ 数据库: localhost:5432"
echo "🔴 Redis: localhost:6379"
```

#### 第三步：数据库初始化脚本

```sql
-- scripts/init-test-db.sql

-- 创建测试用户表
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建测试产品表
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    price DECIMAL(10,2) NOT NULL,
    category VARCHAR(100),
    in_stock BOOLEAN DEFAULT true,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建测试订单表
CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    total_amount DECIMAL(10,2) NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入测试数据
INSERT INTO users (email, username, password_hash, role) VALUES
('test@example.com', 'testuser', '$2b$10$hash123', 'user'),
('admin@example.com', 'admin', '$2b$10$hash456', 'admin');

INSERT INTO products (name, description, price, category, in_stock) VALUES
('测试产品1', '这是测试产品1的描述', 99.99, 'electronics', true),
('测试产品2', '这是测试产品2的描述', 49.99, 'books', true),
('测试产品3', '这是测试产品3的描述', 199.99, 'furniture', false);

-- 创建测试数据索引
CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_products_category ON products(category);
CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id);
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status);
```

#### 第四步：CI/CD集成测试脚本

```yaml
# .github/workflows/test.yml
name: 测试流水线

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: testpass
          POSTGRES_USER: testuser
          POSTGRES_DB: testdb
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

      redis:
        image: redis:7
        options: >-
          --health-cmd "redis-cli ping"
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 6379:6379

    steps:
    - name: 检出代码
      uses: actions/checkout@v3

    - name: 设置Node.js
      uses: actions/setup-node@v3
      with:
        node-version: '18'
        cache: 'npm'

    - name: 安装依赖
      run: |
        npm ci
        pip install -r requirements.txt

    - name: 运行代码质量检查
      run: |
        npm run lint
        npm run type-check

    - name: 运行单元测试
      run: npm run test:unit

    - name: 运行集成测试
      env:
        DATABASE_URL: postgresql://testuser:testpass@localhost:5432/testdb
        REDIS_URL: redis://localhost:6379
      run: npm run test:integration

    - name: 运行端到端测试
      run: |
        docker-compose -f docker-compose.test.yml up -d
        npm run test:e2e
        docker-compose -f docker-compose.test.yml down

    - name: 生成测试报告
      run: |
        npm run test:coverage
        python scripts/test_report_analyzer.py

    - name: 上传测试报告
      uses: actions/upload-artifact@v3
      with:
        name: test-reports
        path: |
          coverage/
          reports/

    - name: 上传覆盖率报告
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage/lcov.info
        flags: unittests
        name: codecov-umbrella
```

这些示例展示了测试工程师技能在不同场景下的应用，包括测试计划制定、API测试、UI测试、报告生成和环境配置等各个方面。