# Draw

## 使用方法：

### 前置条件：具备uv和py 3.14+

- Linux/Unix
```sh
curl -LsSf https://astral.sh/uv/install.sh | sh
```

- Windows
```pwsh
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 安装依赖库

- 直接安装
```shell
uv sync
```

- 使用镜像源加速

```shell
uv sync -i https://mirrors.huaweicloud.com/repository/pypi/simple
```

### 运行

```shell
uv run draw
```
