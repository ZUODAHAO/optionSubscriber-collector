// maizzle.config.cjs
module.exports = {
  build: {
    templates: {
      // 源模板目录
      source: 'templates',
      // 输出目录
      destination: 'dist'
    },
    inlineCSS: true,
    removeUnusedCSS: true
  },
  tailwind: {
    config: './tailwind.config.js'
  }
};
