const zh = document.documentElement.lang === "zh";
const panel = document.querySelector("#search");
const toggle = document.querySelector("nav button");
const input = panel.querySelector("input");
const results = panel.querySelector("div");
let posts;

async function loadPosts() {
  const response = await fetch(panel.dataset.root + "search/search_index.json");
  if (!response.ok) throw new Error(response.status);
  const { docs } = await response.json();
  const articles = new Map();
  for (const doc of docs) {
    const path = doc.location.split("#")[0];
    if (!/^(zh\/)?blog\/[^/]+\/$/.test(path)) continue;
    if (!articles.has(path)) articles.set(path, { path, title: doc.title, text: "" });
    articles.get(path).text += " " + doc.title + " " + doc.text.replace(/<[^>]+>/g, " ");
  }
  return Array.from(articles.values()).sort((a, b) =>
    Number(b.path.startsWith("zh/") === zh) - Number(a.path.startsWith("zh/") === zh));
}

toggle.addEventListener("click", () => {
  panel.hidden = !panel.hidden;
  toggle.setAttribute("aria-expanded", String(!panel.hidden));
  if (!panel.hidden) input.focus();
});

input.addEventListener("input", async () => {
  results.replaceChildren();
  if (!input.value.trim()) return;
  try {
    posts ??= loadPosts();
    const entries = await posts;
    const query = input.value.trim().toLowerCase();
    results.replaceChildren();
    if (!query) return;
    for (const entry of entries) {
      if (!entry.text.toLowerCase().includes(query)) continue;
      const link = document.createElement("a");
      link.href = panel.dataset.root + entry.path;
      link.textContent = entry.title;
      results.append(link);
    }
    if (!results.childElementCount) results.textContent = zh ? "没有找到相关文章" : "No matching posts";
  } catch {
    posts = null;
    results.textContent = zh ? "搜索暂时不可用" : "Search is currently unavailable";
  }
});
