# 测试框架配置参考手册

## Python测试框架

### 1. Pytest框架配置

#### 安装配置
```bash
pip install pytest pytest-cov pytest-html pytest-mock allure-pytest
```

#### pytest.ini 配置文件
```ini
[tool:pytest]
testpaths = tests
python_files = test_*.py *_test.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --strict-markers
    --cov=src
    --cov-report=html:htmlcov
    --cov-report=term-missing
    --html=test-reports/report.html
    --self-contained-html
markers =
    unit: 单元测试
    integration: 集成测试
    smoke: 冒烟测试
    regression: 回归测试
    slow: 慢速测试
```

#### 项目结构
```
project/
├── src/
│   └── module.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── unit/
│   │   ├── test_module.py
│   │   └── test_other.py
│   ├── integration/
│   │   └── test_api.py
│   └── fixtures/
│       └── test_data.json
└── pytest.ini
```

#### conftest.py 示例
```python
import pytest
import json
import os

@pytest.fixture
def test_data():
    """加载测试数据"""
    with open('tests/fixtures/test_data.json', 'r') as f:
        return json.load(f)

@pytest.fixture
def mock_api_response():
    """模拟API响应"""
    return {
        'status': 200,
        'data': {'message': 'success'}
    }

@pytest.fixture(scope='session')
def database_setup():
    """数据库会话级别的设置"""
    # 设置测试数据库
    yield
    # 清理测试数据库
```

### 2. unittest框架配置

#### test_runner.py 配置
```python
import unittest
import sys
import os

# 添加源代码路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# 测试发现和运行
if __name__ == '__main__':
    loader = unittest.TestLoader()
    suite = loader.discover('tests', pattern='test_*.py')
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)
```

## JavaScript测试框架

### 1. Jest框架配置

#### 安装配置
```bash
npm install --save-dev jest @types/jest ts-jest jest-environment-jsdom
```

#### jest.config.js 配置
```javascript
module.exports = {
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  roots: ['<rootDir>/src', '<rootDir>/tests'],
  testMatch: [
    '**/__tests__/**/*.+(ts|tsx|js)',
    '**/*.(test|spec).+(ts|tsx|js)'
  ],
  collectCoverageFrom: [
    'src/**/*.{ts,tsx}',
    '!src/**/*.d.ts',
    '!src/index.ts'
  ],
  coverageDirectory: 'coverage',
  coverageReporters: ['text', 'lcov', 'html'],
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  moduleNameMapping: {
    '^@/(.*)$': '<rootDir>/src/$1'
  }
};
```

#### package.json 测试脚本
```json
{
  "scripts": {
    "test": "jest",
    "test:watch": "jest --watch",
    "test:coverage": "jest --coverage",
    "test:ci": "jest --ci --coverage --watchAll=false"
  }
}
```

#### setup.ts 配置
```typescript
import '@testing-library/jest-dom';
import 'jest-canvas-mock';

// 全局测试配置
global.console = {
  ...console,
  warn: jest.fn(),
  error: jest.fn()
};

// 模拟 API 调用
jest.mock('./api', () => ({
  fetchUserData: jest.fn()
}));
```

### 2. Cypress框架配置

#### cypress.config.js 配置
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
    defaultCommandTimeout: 5000,
    requestTimeout: 5000,
    responseTimeout: 5000
  },
  component: {
    componentFolder: 'src',
    supportFile: 'cypress/support/component.js',
    specPattern: 'src/**/*.cy.{js,jsx,ts,tsx}'
  }
});
```

#### cypress/e2e/login.cy.js 示例
```javascript
describe('用户登录功能', () => {
  beforeEach(() => {
    cy.visit('/login');
  });

  it('应该成功登录有效用户', () => {
    cy.get('[data-testid=username]').type('testuser');
    cy.get('[data-testid=password]').type('password123');
    cy.get('[data-testid=login-button]').click();
    cy.url().should('include', '/dashboard');
  });

  it('应该显示无效凭据错误', () => {
    cy.get('[data-testid=username]').type('invalid');
    cy.get('[data-testid=password]').type('wrong');
    cy.get('[data-testid=login-button]').click();
    cy.get('[data-testid=error-message]')
      .should('be.visible')
      .and('contain', 'Invalid credentials');
  });
});
```

## Java测试框架

### 1. JUnit 5配置

#### pom.xml 依赖配置
```xml
<dependencies>
    <dependency>
        <groupId>org.junit.jupiter</groupId>
        <artifactId>junit-jupiter</artifactId>
        <version>5.9.2</version>
        <scope>test</scope>
    </dependency>
    <dependency>
        <groupId>org.mockito</groupId>
        <artifactId>mockito-core</artifactId>
        <version>5.1.1</version>
        <scope>test</scope>
    </dependency>
    <dependency>
        <groupId>org.mockito</groupId>
        <artifactId>mockito-junit-jupiter</artifactId>
        <version>5.1.1</version>
        <scope>test</scope>
    </dependency>
    <dependency>
        <groupId>org.assertj</groupId>
        <artifactId>assertj-core</artifactId>
        <version>3.24.2</version>
        <scope>test</scope>
    </dependency>
</dependencies>

<build>
    <plugins>
        <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-surefire-plugin</artifactId>
            <version>3.0.0-M9</version>
            <configuration>
                <includes>
                    <include>**/*Test.java</include>
                    <include>**/*Tests.java</include>
                </includes>
            </configuration>
        </plugin>
    </plugins>
</build>
```

#### JUnit 5 测试示例
```java
import org.junit.jupiter.api.*;
import org.mockito.Mock;
import org.mockito.MockitoAnnotations;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

@DisplayName("用户服务测试")
class UserServiceTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private EmailService emailService;

    private UserService userService;

    @BeforeEach
    void setUp() {
        MockitoAnnotations.openMocks(this);
        userService = new UserService(userRepository, emailService);
    }

    @Test
    @DisplayName("应该成功创建用户")
    void shouldCreateUserSuccessfully() {
        // Given
        UserDTO userDTO = new UserDTO("test@example.com", "password");
        User expectedUser = new User(1L, "test@example.com");

        when(userRepository.save(any(User.class))).thenReturn(expectedUser);

        // When
        User result = userService.createUser(userDTO);

        // Then
        assertNotNull(result);
        assertEquals(1L, result.getId());
        assertEquals("test@example.com", result.getEmail());
        verify(emailService).sendWelcomeEmail(expectedUser);
    }

    @Test
    @DisplayName("当邮箱已存在时应该抛出异常")
    void shouldThrowExceptionWhenEmailExists() {
        // Given
        UserDTO userDTO = new UserDTO("existing@example.com", "password");

        when(userRepository.existsByEmail("existing@example.com"))
            .thenReturn(true);

        // When & Then
        assertThrows(UserAlreadyExistsException.class, () ->
            userService.createUser(userDTO));

        verify(userRepository, never()).save(any(User.class));
    }
}
```

### 2. TestNG配置

#### testng.xml 配置
```xml
<!DOCTYPE suite SYSTEM "https://testng.org/testng-1.0.dtd">
<suite name="测试套件">
    <parameter name="baseUrl" value="http://localhost:8080"/>

    <test name="API测试">
        <classes>
            <class name="com.example.APITest"/>
        </classes>
    </test>

    <test name="UI测试">
        <parameter name="browser" value="chrome"/>
        <classes>
            <class name="com.example.UITest"/>
        </classes>
    </test>
</suite>
```

## 通用测试配置

### 1. CI/CD 集成配置

#### GitHub Actions 配置
```yaml
name: 测试流水线

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        node-version: [16.x, 18.x]
        python-version: [3.9, 3.10]

    steps:
    - uses: actions/checkout@v3

    - name: 设置Node.js
      uses: actions/setup-node@v3
      with:
        node-version: ${{ matrix.node-version }}
        cache: 'npm'

    - name: 设置Python
      uses: actions/setup-python@v4
      with:
        python-version: ${{ matrix.python-version }}

    - name: 安装依赖
      run: |
        npm ci
        pip install -r requirements.txt

    - name: 运行测试
      run: |
        npm test
        pytest --cov=src tests/

    - name: 上传覆盖率报告
      uses: codecov/codecov-action@v3
```

### 2. 测试数据管理

#### 测试数据分层策略
```python
# 测试数据工厂模式
class TestDataFactory:
    @staticmethod
    def create_user_data(overrides=None):
        default_data = {
            'email': 'test@example.com',
            'username': 'testuser',
            'password': 'securepassword',
            'role': 'user'
        }
        if overrides:
            default_data.update(overrides)
        return default_data

    @staticmethod
    def create_product_data():
        return {
            'name': '测试产品',
            'price': 99.99,
            'category': 'electronics',
            'in_stock': True
        }
```

### 3. 测试环境配置

#### Docker测试环境
```dockerfile
# Dockerfile.test
FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci

COPY . .
RUN npm run build

EXPOSE 3000

CMD ["npm", "start"]
```

#### docker-compose.test.yml
```yaml
version: '3.8'
services:
  app:
    build:
      context: .
      dockerfile: Dockerfile.test
    ports:
      - "3000:3000"
    environment:
      - NODE_ENV=test
      - DATABASE_URL=postgresql://test:test@db:5432/testdb

  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=test
      - POSTGRES_PASSWORD=test
      - POSTGRES_DB=testdb
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
```

## 测试最佳实践

### 1. 测试金字塔原则
- **单元测试 (70%)**：快速、独立、覆盖核心逻辑
- **集成测试 (20%)**：测试组件间交互
- **端到端测试 (10%)**：模拟用户完整流程

### 2. 测试命名规范
```python
# 测试方法命名：should_期望结果_when_条件_state_状态
def should_return_user_object_when_valid_id_provided_state_initial():
    pass

# 测试类命名：测试的类名 + Test
class UserServiceTest:
    pass
```

### 3. 测试断言最佳实践
```python
# 使用具体的断言
assert result.status_code == 200
assert len(response.data) > 0

# 避免模糊的断言
assert response  # 不明确
```

### 4. Mock和Stub使用原则
- **Mock**：验证交互行为
- **Stub**：提供测试数据
- **Fake**：简化实现用于测试
- **Spy**：包装真实对象记录调用