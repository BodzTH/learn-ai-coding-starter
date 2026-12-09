import path from "node:path";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloplang.run-slop",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "run_slop",
        description: "Run a SlopLang file with Sloperator and return stdout, stderr, and exitCode.",
        input: {
          type: "object",
          properties: {
            file: {
              type: "string",
              description: "Path to the .slop file to run, relative to the project root or absolute.",
            },
          },
          required: ["file"],
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            stdout: { type: "string" },
            stderr: { type: "string" },
            exitCode: { type: "number" },
          },
          required: ["stdout", "stderr", "exitCode"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async (input) => {
          const { file } = input as { file: string };
          const filePath = path.isAbsolute(file) ? file : path.join(ctx.location.directory, file);

          const proc = Bun.spawn(
            ["uv", "run", "--no-active", "sloperator.py", filePath],
            {
              cwd: ctx.location.directory,
              stdout: "pipe",
              stderr: "pipe",
            },
          );

          const [stdout, stderr, exitCode] = await Promise.all([
            new Response(proc.stdout).text(),
            new Response(proc.stderr).text(),
            proc.exited,
          ]);

          return {
            output: { stdout, stderr, exitCode },
          };
        },
      });
    });

    await ctx.tool.transform((editor) => {
      editor.update("run_slop", (tool) => {
        tool.description +=
          " Use this tool to run individual .slop examples when checking language behavior. Use the test suite for regression testing.";
      });
    });
  },
});
