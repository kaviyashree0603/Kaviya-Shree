# 1. Verify Docker is running
docker info

# 2. Install uv and Harbor
curl -LsSf https://astral.sh/uv/install.sh | sh
uv tool install harbor
uv tool update-shell

# 3. Clone official Harbor examples and create your project folder
git clone --depth 1 https://github.com/laude-institute/harbor.git /tmp/harbor-examples
mkdir -p ~/harbor-rl-canary-kaviyashree0603/tasks
cp -r /tmp/harbor-examples/examples/tasks/hello-world ~/harbor-rl-canary-kaviyashree0603/tasks/reconcile-bug
cd ~/harbor-rl-canary-kaviyashree0603

# 4. Export your free API key (Google AI Studio recommended)
export GEMINI_API_KEY="your-api-key-here"
