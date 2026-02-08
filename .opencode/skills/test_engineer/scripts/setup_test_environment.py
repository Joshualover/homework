#!/usr/bin/env python3
"""
测试环境自动化配置脚本
支持多种测试环境的快速搭建和配置
"""

import os
import sys
import subprocess
import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional
import logging

class TestEnvironmentSetup:
    """测试环境自动配置器"""

    def __init__(self, project_root: str = "."):
        self.project_root = Path(project_root).resolve()
        self.config = self._load_config()
        self.logger = self._setup_logger()

    def _load_config(self) -> Dict:
        """加载测试环境配置"""
        config_file = self.project_root / "test_config.json"

        default_config = {
            "project_name": "test_project",
            "test_frameworks": {
                "python": {
                    "framework": "pytest",
                    "version": ">=7.0.0",
                    "dependencies": [
                        "pytest",
                        "pytest-cov",
                        "pytest-html",
                        "pytest-mock",
                        "requests"
                    ]
                },
                "javascript": {
                    "framework": "jest",
                    "version": ">=29.0.0",
                    "dependencies": [
                        "jest",
                        "@types/jest",
                        "ts-jest",
                        "@testing-library/jest-dom"
                    ]
                },
                "java": {
                    "framework": "junit",
                    "version": "5.9.2",
                    "dependencies": [
                        "org.junit.jupiter:junit-jupiter",
                        "org.mockito:mockito-core",
                        "org.assertj:assertj-core"
                    ]
                }
            },
            "database": {
                "type": "postgresql",
                "version": "15",
                "test_database": "testdb",
                "test_user": "testuser",
                "test_password": "testpass"
            },
            "services": {
                "redis": True,
                "elasticsearch": False,
                "mock_server": True
            },
            "directories": {
                "tests": "tests",
                "test_data": "tests/fixtures",
                "reports": "test_reports",
                "coverage": "coverage",
                "logs": "logs"
            }
        }

        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                user_config = json.load(f)
                # 合并配置
                for key, value in user_config.items():
                    if key in default_config and isinstance(default_config[key], dict):
                        default_config[key].update(value)
                    else:
                        default_config[key] = value
        else:
            # 创建默认配置文件
            with open(config_file, 'w', encoding='utf-8') as f:
                json.dump(default_config, f, indent=2, ensure_ascii=False)

        return default_config

    def _setup_logger(self) -> logging.Logger:
        """设置日志记录器"""
        logger = logging.getLogger("TestEnvironmentSetup")
        logger.setLevel(logging.INFO)

        if not logger.handlers:
            # 控制台处理器
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)

            # 文件处理器
            log_dir = self.project_root / self.config["directories"]["logs"]
            log_dir.mkdir(exist_ok=True)

            file_handler = logging.FileHandler(
                log_dir / "test_setup.log",
                encoding='utf-8'
            )
            file_handler.setLevel(logging.DEBUG)

            # 格式化器
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            console_handler.setFormatter(formatter)
            file_handler.setFormatter(formatter)

            logger.addHandler(console_handler)
            logger.addHandler(file_handler)

        return logger

    def create_project_structure(self) -> None:
        """创建项目目录结构"""
        self.logger.info("🏗️ 创建项目目录结构...")

        directories = [
            "tests",
            "tests/unit",
            "tests/integration",
            "tests/e2e",
            "tests/fixtures",
            "tests/mocks",
            "test_reports",
            "coverage",
            "logs",
            "scripts",
            "config"
        ]

        for directory in directories:
            dir_path = self.project_root / directory
            dir_path.mkdir(parents=True, exist_ok=True)

            # 创建__init__.py文件（Python项目）
            if directory.startswith("tests") and directory != "tests/fixtures":
                (dir_path / "__init__.py").touch()

        self.logger.info("✅ 项目目录结构创建完成")

    def setup_python_environment(self) -> None:
        """设置Python测试环境"""
        self.logger.info("🐍 设置Python测试环境...")

        python_config = self.config["test_frameworks"]["python"]

        # 安装Python依赖
        requirements = [
            f'{dep}=="{version}"' if version else dep
            for dep, version in python_config.get("dependencies", {}).items()
        ]
        requirements.extend(python_config.get("dependencies", []))

        try:
            subprocess.run([
                sys.executable, "-m", "pip", "install"
            ] + requirements, check=True, capture_output=True)
            self.logger.info("✅ Python依赖安装完成")
        except subprocess.CalledProcessError as e:
            self.logger.error(f"❌ Python依赖安装失败: {e}")
            return

        # 创建pytest.ini配置文件
        pytest_config = f"""[tool:pytest]
testpaths = tests
python_files = test_*.py *_test.py
python_classes = Test*
python_functions = test_*
addopts =
    -v
    --tb=short
    --strict-markers
    --cov={self.config["project_name"]}
    --cov-report=html:{self.config["directories"]["coverage"]}
    --cov-report=term-missing
    --html={self.config["directories"]["reports"]}/report.html
    --self-contained-html
markers =
    unit: 单元测试
    integration: 集成测试
    e2e: 端到端测试
    smoke: 冒烟测试
    regression: 回归测试
    slow: 慢速测试
    api: API测试
    ui: UI测试
"""

        pytest_ini = self.project_root / "pytest.ini"
        with open(pytest_ini, 'w', encoding='utf-8') as f:
            f.write(pytest_config)

        # 创建requirements-test.txt
        with open(self.project_root / "requirements-test.txt", 'w', encoding='utf-8') as f:
            f.write("\n".join(requirements))

        self.logger.info("✅ Python测试环境配置完成")

    def setup_javascript_environment(self) -> None:
        """设置JavaScript测试环境"""
        self.logger.info("🟨 设置JavaScript测试环境...")

        js_config = self.config["test_frameworks"]["javascript"]

        # 检查是否是Node.js项目
        if not (self.project_root / "package.json").exists():
            self.logger.warning("⚠️ 未找到package.json，跳过JavaScript环境配置")
            return

        try:
            # 安装JavaScript依赖
            dependencies = js_config["dependencies"]
            subprocess.run([
                "npm", "install", "--save-dev"
            ] + dependencies, check=True, capture_output=True)

            self.logger.info("✅ JavaScript依赖安装完成")
        except subprocess.CalledProcessError as e:
            self.logger.error(f"❌ JavaScript依赖安装失败: {e}")
            return

        # 创建Jest配置文件
        jest_config = f"""module.exports = {{
  preset: 'ts-jest',
  testEnvironment: 'jsdom',
  roots: ['<rootDir>/tests'],
  testMatch: [
    '**/__tests__/**/*.+(ts|tsx|js)',
    '**/*.(test|spec).+(ts|tsx|js)'
  ],
  collectCoverageFrom: [
    'src/**/*{{ts,tsx,js}}',
    '!src/**/*.d.ts',
    '!src/index.ts'
  ],
  coverageDirectory: '{self.config["directories"]["coverage"]}',
  coverageReporters: ['text', 'lcov', 'html'],
  setupFilesAfterEnv: ['<rootDir>/tests/setup.ts'],
  moduleNameMapping: {{
    '^@/(.*)$': '<rootDir>/src/$1'
  }},
  testTimeout: 10000,
  reporters: [
    'default',
    ['jest-html-reporters', {{
      publicPath: './{self.config["directories"]["reports"]}',
      filename: 'report.html',
      expand: true
    }}]
  ]
}};
"""

        jest_config_file = self.project_root / "jest.config.js"
        with open(jest_config_file, 'w', encoding='utf-8') as f:
            f.write(jest_config)

        # 更新package.json测试脚本
        package_json_path = self.project_root / "package.json"
        if package_json_path.exists():
            with open(package_json_path, 'r', encoding='utf-8') as f:
                package_data = json.load(f)

            if "scripts" not in package_data:
                package_data["scripts"] = {}

            test_scripts = {
                "test": "jest",
                "test:watch": "jest --watch",
                "test:coverage": "jest --coverage",
                "test:unit": "jest --testPathPattern=unit",
                "test:integration": "jest --testPathPattern=integration",
                "test:e2e": "jest --testPathPattern=e2e",
                "test:ci": "jest --ci --coverage --watchAll=false"
            }

            package_data["scripts"].update(test_scripts)

            with open(package_json_path, 'w', encoding='utf-8') as f:
                json.dump(package_data, f, indent=2, ensure_ascii=False)

        self.logger.info("✅ JavaScript测试环境配置完成")

    def setup_java_environment(self) -> None:
        """设置Java测试环境"""
        self.logger.info("☕ 设置Java测试环境...")

        java_config = self.config["test_frameworks"]["java"]

        # 检查是否是Maven项目
        if (self.project_root / "pom.xml").exists():
            self._setup_maven_environment(java_config)
        # 检查是否是Gradle项目
        elif (self.project_root / "build.gradle").exists():
            self._setup_gradle_environment(java_config)
        else:
            self.logger.warning("⚠️ 未找到Maven或Gradle配置文件，跳过Java环境配置")

        self.logger.info("✅ Java测试环境配置完成")

    def _setup_maven_environment(self, java_config: Dict) -> None:
        """配置Maven测试环境"""
        dependencies = java_config["dependencies"]

        maven_deps = []
        for dep in dependencies:
            if ":" in dep:
                group_id, artifact_id, version = dep.split(":")
                maven_deps.append(f"""
    <dependency>
        <groupId>{group_id}</groupId>
        <artifactId>{artifact_id}</artifactId>
        <version>{version}</version>
        <scope>test</scope>
    </dependency>""")

        # 读取现有的pom.xml
        pom_xml_path = self.project_root / "pom.xml"
        if pom_xml_path.exists():
            with open(pom_xml_path, 'r', encoding='utf-8') as f:
                pom_content = f.read()

            # 这里应该使用XML解析器，为简化起见直接字符串操作
            if "<dependencies>" in pom_content:
                # 在dependencies节点中添加测试依赖
                deps_section = "".join(maven_deps)
                pom_content = pom_content.replace(
                    "</dependencies>",
                    f"    <!-- Test dependencies -->{deps_section}\n</dependencies>"
                )

                with open(pom_xml_path, 'w', encoding='utf-8') as f:
                    f.write(pom_content)

            self.logger.info("✅ Maven测试依赖配置完成")

    def _setup_gradle_environment(self, java_config: Dict) -> None:
        """配置Gradle测试环境"""
        dependencies = java_config["dependencies"]

        gradle_deps = []
        for dep in dependencies:
            if ":" in dep:
                group_id, artifact_id, version = dep.split(":")
                gradle_deps.append(f"testImplementation '{group_id}:{artifact_id}:{version}'")

        # 创建或更新build.gradle
        build_gradle_path = self.project_root / "build.gradle"
        test_content = f"""
// Test dependencies
{chr(10).join(gradle_deps)}

test {{
    useJUnitPlatform()
    testLogging {{
        events "passed", "skipped", "failed"
    }}
}}
"""

        if build_gradle_path.exists():
            with open(build_gradle_path, 'a', encoding='utf-8') as f:
                f.write(test_content)
        else:
            with open(build_gradle_path, 'w', encoding='utf-8') as f:
                f.write(test_content)

        self.logger.info("✅ Gradle测试依赖配置完成")

    def create_test_templates(self) -> None:
        """创建测试模板文件"""
        self.logger.info("📝 创建测试模板文件...")

        # Python测试模板
        python_test_template = '''"""
测试模板文件
"""
import pytest
from unittest.mock import Mock, patch
import sys
import os

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..'))

from {module_name} import {class_name}


class Test{class_name}:
    """{class_name}测试类"""

    def setup_method(self):
        """每个测试方法执行前的设置"""
        self.{instance_name} = {class_name}()

    def teardown_method(self):
        """每个测试方法执行后的清理"""
        pass

    @pytest.fixture
    def sample_data(self):
        """测试数据fixture"""
        return {{
            "key": "value",
            "number": 42
        }}

    def test_{class_name_lower}_creation(self):
        """测试{class_name}实例创建"""
        assert self.{instance_name} is not None

    def test_{class_name_lower}_basic_functionality(self, sample_data):
        """测试{class_name}基本功能"""
        result = self.{instance_name}.some_method(sample_data["key"])
        assert result is not None

    @pytest.mark.parametrize("input_data,expected_output", [
        ("input1", "output1"),
        ("input2", "output2"),
        ("input3", "output3")
    ])
    def test_{class_name_lower}_with_different_inputs(self, input_data, expected_output):
        """参数化测试"""
        result = self.{instance_name}.some_method(input_data)
        assert result == expected_output

    @patch('{module_name}.external_dependency')
    def test_{class_name_lower}_with_mock(self, mock_dependency):
        """使用Mock的测试"""
        mock_dependency.return_value = "mocked_result"

        result = self.{instance_name}.method_using_dependency()
        assert result == "mocked_result"
        mock_dependency.assert_called_once()
'''

        # JavaScript测试模板
        js_test_template = '''/**
 * 测试模板文件
 */

const {{ {functionName} }} = require('../../src/{moduleFile}');

describe('{moduleName}', () => {{
  let sampleData;

  beforeEach(() => {{
    // 每个测试前的设置
    sampleData = {{
      key: 'value',
      number: 42
    }};
  }});

  afterEach(() => {{
    // 每个测试后的清理
    jest.clearAllMocks();
  }});

  describe('{functionName}', () => {{
    it('应该正确执行基本功能', () => {{
      const result = {functionName}(sampleData.key);
      expect(result).toBeDefined();
    }});

    it('应该处理不同的输入', () => {{
      const testCases = [
        ['input1', 'output1'],
        ['input2', 'output2'],
        ['input3', 'output3']
      ];

      testCases.forEach(([input, expected]) => {{
        const result = {functionName}(input);
        expect(result).toBe(expected);
      }});
    }});

    it('应该正确处理异常情况', () => {{
      expect(() => {{
        {functionName}(null);
      }}).toThrow();
    }});

    it('应该与外部依赖正确交互', () => {{
      // Mock外部依赖
      jest.mock('../../src/dependency', () => ({{
        externalMethod: jest.fn().mockReturnValue('mocked_result')
      }}));

      const {{ externalMethod }} = require('../../src/dependency');

      const result = {functionName}();

      expect(externalMethod).toHaveBeenCalled();
      expect(result).toBe('expected_result');
    }});
  }});
}});
'''

        # 创建Python测试模板
        tests_dir = self.project_root / "tests" / "unit"
        with open(tests_dir / "test_template.py", 'w', encoding='utf-8') as f:
            f.write(python_test_template)

        # 创建JavaScript测试模板
        js_tests_dir = self.project_root / "tests" / "unit"
        with open(js_tests_dir / "test_template.js", 'w', encoding='utf-8') as f:
            f.write(js_test_template)

        self.logger.info("✅ 测试模板文件创建完成")

    def setup_database(self) -> None:
        """设置测试数据库"""
        self.logger.info("🗄️ 设置测试数据库...")

        db_config = self.config["database"]

        if db_config["type"] == "postgresql":
            self._setup_postgresql(db_config)
        elif db_config["type"] == "mysql":
            self._setup_mysql(db_config)
        elif db_config["type"] == "sqlite":
            self._setup_sqlite(db_config)

        self.logger.info("✅ 测试数据库设置完成")

    def _setup_postgresql(self, db_config: Dict) -> None:
        """设置PostgreSQL测试数据库"""
        db_name = db_config["test_database"]
        db_user = db_config["test_user"]
        db_password = db_config["test_password"]

        # 创建数据库初始化SQL脚本
        init_sql = f"""-- PostgreSQL测试数据库初始化脚本
-- 创建测试数据库（如果不存在）
CREATE DATABASE {db_name};

-- 连接到测试数据库
\\c {db_name};

-- 创建测试用户（如果不存在）
DO $$
BEGIN
   IF NOT EXISTS (
      SELECT FROM pg_catalog.pg_roles
      WHERE  rolname = '{db_user}') THEN

      CREATE ROLE {db_user} LOGIN PASSWORD '{db_password}';
   END IF;
END
$$;

-- 授权测试用户
GRANT ALL PRIVILEGES ON DATABASE {db_name} TO {db_user};

-- 创建测试表结构
CREATE TABLE IF NOT EXISTS test_users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS test_products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    category VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 插入测试数据
INSERT INTO test_users (email, username) VALUES
('test@example.com', 'testuser'),
('admin@example.com', 'adminuser')
ON CONFLICT (email) DO NOTHING;

INSERT INTO test_products (name, price, category) VALUES
('测试产品1', 99.99, 'electronics'),
('测试产品2', 49.99, 'books'),
('测试产品3', 199.99, 'furniture')
ON CONFLICT DO NOTHING;

-- 创建索引
CREATE INDEX IF NOT EXISTS idx_test_users_email ON test_users(email);
CREATE INDEX IF NOT EXISTS idx_test_products_category ON test_products(category);
"""

        scripts_dir = self.project_root / "scripts"
        with open(scripts_dir / "init_test_db.sql", 'w', encoding='utf-8') as f:
            f.write(init_sql)

        # 创建Docker Compose配置
        docker_compose = f"""version: '3.8'

services:
  test-db:
    image: postgres:15-alpine
    environment:
      POSTGRES_DB: {db_name}
      POSTGRES_USER: {db_user}
      POSTGRES_PASSWORD: {db_password}
    ports:
      - "5432:5432"
    volumes:
      - postgres_test_data:/var/lib/postgresql/data
      - ./scripts/init_test_db.sql:/docker-entrypoint-initdb.d/init.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U {db_user} -d {db_name}"]
      interval: 10s
      timeout: 5s
      retries: 5

volumes:
  postgres_test_data:
"""

        with open(self.project_root / "docker-compose.test.yml", 'w', encoding='utf-8') as f:
            f.write(docker_compose)

    def _setup_mysql(self, db_config: Dict) -> None:
        """设置MySQL测试数据库"""
        # MySQL配置实现
        pass

    def _setup_sqlite(self, db_config: Dict) -> None:
        """设置SQLite测试数据库"""
        # SQLite配置实现
        pass

    def create_ci_cd_config(self) -> None:
        """创建CI/CD配置文件"""
        self.logger.info("🔄 创建CI/CD配置文件...")

        # GitHub Actions配置
        github_actions = f"""name: 测试流水线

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
        python-version: [3.9, '3.10', 3.11]

    services:
      postgres:
        image: postgres:15
        env:
          POSTGRES_PASSWORD: {self.config["database"]["test_password"]}
          POSTGRES_USER: {self.config["database"]["test_user"]}
          POSTGRES_DB: {self.config["database"]["test_database"]}
        options: >-
          --health-cmd pg_isready
          --health-interval 10s
          --health-timeout 5s
          --health-retries 5
        ports:
          - 5432:5432

    steps:
    - name: 检出代码
      uses: actions/checkout@v3

    - name: 设置Node.js
      uses: actions/setup-node@v3
      with:
        node-version: ${{{{ matrix.node-version }}}}
        cache: 'npm'

    - name: 设置Python
      uses: actions/setup-python@v4
      with:
        python-version: ${{{{ matrix.python-version }}}}
        cache: 'pip'

    - name: 安装依赖
      run: |
        npm ci
        pip install -r requirements-test.txt

    - name: 运行代码质量检查
      run: |
        npm run lint
        npm run type-check
        flake8 tests/

    - name: 运行Python测试
      env:
        DATABASE_URL: postgresql://{self.config["database"]["test_user"]}:{self.config["database"]["test_password"]}@localhost:5432/{self.config["database"]["test_database"]}
      run: |
        pytest --cov={self.config["project_name"]} --junitxml=test-reports/python-junit.xml

    - name: 运行JavaScript测试
      env:
        DATABASE_URL: postgresql://{self.config["database"]["test_user"]}:{self.config["database"]["test_password"]}@localhost:5432/{self.config["database"]["test_database"]}
      run: |
        npm run test:ci

    - name: 上传测试报告
      uses: actions/upload-artifact@v3
      if: always()
      with:
        name: test-reports-${{{{ matrix.python-version }}}}-${{{{ matrix.node-version }}}}
        path: |
          test-reports/
          coverage/
          junit-reports/

    - name: 上传覆盖率报告
      uses: codecov/codecov-action@v3
      if: matrix.python-version == '3.10' && matrix.node-version == '18.x'
      with:
        files: |
          ./coverage/lcov.info
          ./coverage/coverage.xml
        flags: unittests
        name: codecov-umbrella
        fail_ci_if_error: true
"""

        github_dir = self.project_root / ".github" / "workflows"
        github_dir.mkdir(parents=True, exist_ok=True)

        with open(github_dir / "test.yml", 'w', encoding='utf-8') as f:
            f.write(github_actions)

        self.logger.info("✅ CI/CD配置文件创建完成")

    def run_setup(self) -> None:
        """运行完整的测试环境设置"""
        self.logger.info("🚀 开始设置测试环境...")

        try:
            # 1. 创建项目结构
            self.create_project_structure()

            # 2. 设置编程语言环境
            if (self.project_root / "requirements.txt").exists() or (self.project_root / "setup.py").exists():
                self.setup_python_environment()

            if (self.project_root / "package.json").exists():
                self.setup_javascript_environment()

            if (self.project_root / "pom.xml").exists() or (self.project_root / "build.gradle").exists():
                self.setup_java_environment()

            # 3. 创建测试模板
            self.create_test_templates()

            # 4. 设置数据库
            self.setup_database()

            # 5. 创建CI/CD配置
            self.create_ci_cd_config()

            self.logger.info("🎉 测试环境设置完成！")
            self.logger.info(f"📊 测试报告目录: {self.project_root / self.config['directories']['reports']}")
            self.logger.info(f"📈 覆盖率报告目录: {self.project_root / self.config['directories']['coverage']}")

        except Exception as e:
            self.logger.error(f"❌ 测试环境设置失败: {e}")
            raise


def main():
    """主函数"""
    import argparse

    parser = argparse.ArgumentParser(description="测试环境自动化配置工具")
    parser.add_argument(
        "--project-root",
        default=".",
        help="项目根目录路径 (默认: 当前目录)"
    )
    parser.add_argument(
        "--language",
        choices=["python", "javascript", "java", "all"],
        default="all",
        help="要配置的编程语言 (默认: all)"
    )
    parser.add_argument(
        "--skip-database",
        action="store_true",
        help="跳过数据库配置"
    )
    parser.add_argument(
        "--skip-cicd",
        action="store_true",
        help="跳过CI/CD配置"
    )

    args = parser.parse_args()

    setup = TestEnvironmentSetup(args.project_root)

    if args.language != "all":
        if args.language == "python":
            setup.create_project_structure()
            setup.setup_python_environment()
        elif args.language == "javascript":
            setup.create_project_structure()
            setup.setup_javascript_environment()
        elif args.language == "java":
            setup.create_project_structure()
            setup.setup_java_environment()
    else:
        setup.run_setup()


if __name__ == "__main__":
    main()