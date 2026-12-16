/** Run: node scripts/verify_content.cjs */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const matter = require("gray-matter");

function entries(directory) {
  return fs.readdirSync(directory).filter((file) => file.endsWith(".mdx")).map((file) => {
    const { data, content } = matter(fs.readFileSync(path.join(directory, file), "utf8"));
    assert.ok(data.title && data.summary && data.tag, file + ": required metadata");
    assert.ok(!Number.isNaN(Date.parse(data.publishedAt)), file + ": publication date");
    for (const image of [data.image, ...(data.images || [])].filter(Boolean)) {
      assert.ok(fs.existsSync(path.join("public", image)), file + ": image missing " + image);
    }
    return { slug: file.slice(0, -4), data, content };
  });
}
const blogs = entries("src/app/blog/posts");
const projects = entries("src/app/work/projects");
const privateProjects = projects.filter(({ data }) => data.visibility === "private");
const publicProjects = projects.filter(({ data }) => data.visibility !== "private");
assert.ok(blogs.length >= 7, "Expected at least seven original articles");
assert.ok(privateProjects.length > 0, "Expected private case studies");
const routes = new Set([...blogs.map(({ slug }) => "/blog/" + slug), ...projects.map(({ slug }) => "/work/" + slug)]);
for (const { slug, data, content } of [...blogs, ...privateProjects]) {
  assert.ok(data.image && data.imageAlt, slug + ": cover and alt text");
  for (const [, url] of content.matchAll(/\]\((\/(?:blog|work)\/[^)]+)\)/g)) {
    assert.ok(routes.has(url), slug + ": missing internal route " + url);
  }
  if (data.visibility === "private") {
    assert.ok(!data.link, slug + ": private projects should omit link metadata");
    assert.ok(!/https?:\/\//i.test(content), slug + ": private case studies should only use internal links");
  } else {
    assert.ok(content.split(/\s+/).length >= 250, slug + ": substantial article body");
    assert.ok(/\]\(https:\/\//.test(content), slug + ": source references missing");
  }
  // Only publicly approved GitHub project URLs may appear in these new files.
  for (const [, url] of content.matchAll(/https:\/\/github\.com\/simlexx-k\/([^/)\s]+)/g)) {
    assert.ok(publicProjects.some(({ slug }) => slug === url), "Unknown/private repository link in " + slug);
  }
}
assert.equal(require("next-mdx-remote/package.json").version, "6.0.0");
console.log(`Verified ${blogs.length} articles, ${publicProjects.length} public projects and ${privateProjects.length} private case studies; assets, internal links and repository privacy checks passed.`);
