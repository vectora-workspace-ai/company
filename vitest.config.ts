import { defineConfig } from "vitest/config";
import viteReact from "@vitejs/plugin-react";
import { fileURLToPath } from "node:url";

export default defineConfig({
  resolve: {
    alias: {
      "#": fileURLToPath(new URL("./src", import.meta.url)),
    },
  },
  plugins: [viteReact()],
  test: {
    environment: "jsdom",
    globals: true,
    setupFiles: ["./vitest.setup.ts"],
    coverage: {
      provider: "v8",
      reporter: ["text", "html"],
      reportsDirectory: "coverage",
      include: ["src/**"],
      skipFull: true,
      exclude: [
        "**/*.gen.ts",
        "**/*.d.ts",
        "**/__tests__/**",
        "src/paraglide/**", // saída gerada do Paraglide, não é código nosso
        "src/router.tsx", // instancia o router (wiring)
        "src/routeTree.gen.ts",
        "**/*.css",
      ],
    },
  },
});
