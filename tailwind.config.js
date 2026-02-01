// tailwind.config.js
module.exports = {
  darkMode: false,
  theme: {
    extend: {}
  },
  // 关闭 Tailwind Preflight 避免重置邮件客户端默认样式
  corePlugins: {
    preflight: false
  },
  // 告诉 Tailwind 去哪里扫描类名
  content: [
    './templates/**/*.html',
    './templates/**/*.njk'
  ]
};
