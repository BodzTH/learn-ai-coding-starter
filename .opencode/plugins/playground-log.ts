import { appendFile, mkdir } from "node:fs/promises";
import path from "node:path";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloplang.playground-log",
  setup: async (ctx) => {
    const logPath = path.join(ctx.location.directory, "logs", "plugin-playground.log");

    await ctx.shell.hook("create.before", async (event) => {
      if (!event.command.includes("playground/server.py")) return;

      await mkdir(path.dirname(logPath), { recursive: true });
      await appendFile(
        logPath,
        `${new Date().toISOString()} playground shell request: ${event.command}\n`,
        "utf8",
      );
    });
  },
});
