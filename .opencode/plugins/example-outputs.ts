import { readdir } from "node:fs/promises";
import path from "node:path";
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "sloplang.example-outputs",
  setup: async (ctx) => {
    await ctx.tool.transform((tools) => {
      tools.add({
        name: "example_outputs",
        description:
          "Run every examples/*.slop file with Sloperator and return each file's name, exit code, and first output line.",
        input: {
          type: "object",
          properties: {},
          additionalProperties: false,
        },
        output: {
          type: "object",
          properties: {
            examples: {
              type: "array",
              items: {
                type: "object",
                properties: {
                  name: { type: "string" },
                  exitCode: { type: "number" },
                  firstLine: { type: "string" },
                },
                required: ["name", "exitCode", "firstLine"],
                additionalProperties: false,
              },
            },
          },
          required: ["examples"],
          additionalProperties: false,
        },
        options: { codemode: false },
        execute: async () => {
          const examplesDirectory = path.join(ctx.location.directory, "examples");
          const files = (await readdir(examplesDirectory))
            .filter((file) => file.endsWith(".slop"))
            .sort();

          const examples = await Promise.all(
            files.map(async (name) => {
              const proc = Bun.spawn(
                ["uv", "run", "--no-active", "sloperator.py", path.join(examplesDirectory, name)],
                {
                  cwd: ctx.location.directory,
                  stdout: "pipe",
                  stderr: "pipe",
                },
              );

              const [stdout, , exitCode] = await Promise.all([
                new Response(proc.stdout).text(),
                new Response(proc.stderr).text(),
                proc.exited,
              ]);

              return {
                name,
                exitCode,
                firstLine: stdout.split("\n")[0],
              };
            }),
          );

          return { output: { examples } };
        },
      });
    });
  },
});
