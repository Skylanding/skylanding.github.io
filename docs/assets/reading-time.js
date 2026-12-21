document.addEventListener("DOMContentLoaded", function () {
  var path = location.pathname;
  if (path.indexOf("/blog/") === -1) return;
  if (path.match(/\/blog\/?$/) || path.match(/\/blog\/index/)) return;

  var article = document.querySelector(".post, .md-content__inner");
  if (!article) return;

  var text = article.innerText || "";
  var cjk = (text.match(/[\u4e00-\u9fff\u3400-\u4dbf]/g) || []).length;
  var latin = text.replace(/[\u4e00-\u9fff\u3400-\u4dbf]/g, "")
    .split(/\s+/)
    .filter(Boolean).length;

  var minutes = Math.ceil(cjk / 400 + latin / 200);
  if (minutes < 1) return;

  var isZh = document.documentElement.lang === "zh" ||
    location.pathname.indexOf("/zh/") !== -1;

  var byline = article.querySelector(".byline");
  if (byline) {
    byline.append(" · " + minutes + (isZh ? " 分钟阅读" : " min read"));
  }
});
