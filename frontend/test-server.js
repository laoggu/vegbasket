import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

// 获取当前文件的目录名（ES 模块中没有 __dirname）
const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const server = http.createServer((req, res) => {
    console.log('请求路径:', req.url);

    // 尝试访问不同的路径
    const filePath = req.url === '/' ? '/index.html' : req.url;
    const fullPath = path.join(__dirname, 'public', filePath);

    console.log('查找文件:', fullPath);

    fs.readFile(fullPath, (err, content) => {
        if (err) {
            console.log('文件未找到:', fullPath);
            res.writeHead(404);
            res.end('文件未找到: ' + fullPath);
        } else {
            const ext = path.extname(fullPath);
            let contentType = 'text/html';

            if (ext === '.js') contentType = 'text/javascript';
            else if (ext === '.css') contentType = 'text/css';
            else if (ext === '.json') contentType = 'application/json';

            res.writeHead(200, { 'Content-Type': contentType });
            res.end(content);
        }
    });
});

const PORT = 3000;
server.listen(PORT, () => {
    console.log(`测试服务器运行在 http://localhost:${PORT}`);
    console.log('尝试访问:');
    console.log(`- http://localhost:${PORT}/`);
    console.log(`- http://localhost:${PORT}/index.html`);
});