import { appendFile, mkdir } from "node:fs/promises";
import path from "node:path";
import { Plugin } from "@opencode/plugin";

const EDIT_TOOLS = new Set(["edit", "write", "patch"]);

export default Plugin.define({
  id: "sloplang.edit-log",
  setup: async (ctx) => {
    const logPath = path.join(ctx.location.directory, "logs", "plugin-tools.log");

    await ctx.tool.hook("execute.after", async (event) => {
      if (event.status !== "completed" || !EDIT_TOOLS.has(event.tool)) return;

      await mkdir(path.dirname(logPath), { recursive: true });
      await appendFile(
        logPath,
        `${JSON.stringify({ tool: event.tool, status: event.status })}\n`,
        "utf8",
      );
    });
  },
});
