module.exports = {
  apps: [{
    name: 'frontend',
    script: 'npx',
    args: 'serve build -s -l 3010',
    cwd: '/www/wwwroot/leads-scraper/frontend',
    interpreter: 'none'
  }]
};