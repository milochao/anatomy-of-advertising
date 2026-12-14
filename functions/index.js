// All custom domains share this Pages deployment. Keep the existing Anatomy
// subdomain opening the app while the other hostnames serve the portfolio.
export function onRequest(context) {
  const url = new URL(context.request.url);
  const isRoot = url.pathname === "/" || url.pathname === "/index.html";

  if (url.hostname === "aoa.milochao.com" && isRoot) {
    url.pathname = "/anatomy-of-advertising/";
    return Response.redirect(url.toString(), 302);
  }

  return context.next();
}
