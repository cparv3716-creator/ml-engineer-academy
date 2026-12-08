import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import { describe, it, expect } from "vitest";
import { Providers } from "@/components/providers";
import { Quiz, Lesson } from "@/components/learning";
import { lessons } from "@/lib/curriculum";
describe("learning workflows", () => {
  it("assesses an answer and persists the score", async () => {
    render(
      <Providers>
        <Quiz id="python-variables" />
      </Providers>,
    );
    await waitFor(() =>
      expect(
        screen.getByRole("button", { name: "Check answer" }),
      ).toBeDisabled(),
    );
    fireEvent.click(screen.getByLabelText("int"));
    fireEvent.click(screen.getByRole("button", { name: "Check answer" }));
    expect(screen.getByRole("status")).toHaveTextContent("Correct.");
    expect(
      JSON.parse(localStorage.getItem("mlea.progress.v1")!).scores[
        "python-variables"
      ],
    ).toBe(100);
  });
  it("persists lesson notes, bookmark and completion", async () => {
    render(
      <Providers>
        <Lesson
          lesson={lessons[0]}
          content={{
            title: lessons[0].title,
            sections: ["Introduction"],
            blocks: [
              {
                type: "markdown",
                source:
                  "## Introduction\nActual authored content is supplied by the server resolver.",
              },
            ],
          }}
        />
      </Providers>,
    );
    await screen.findByRole("button", { name: "Mark as complete" });
    fireEvent.change(screen.getByLabelText("Personal lesson notes"), {
      target: { value: "Names refer to objects." },
    });
    fireEvent.click(screen.getByRole("button", { name: "Bookmark" }));
    fireEvent.click(screen.getByRole("button", { name: "Mark as complete" }));
    await waitFor(() => {
      const p = JSON.parse(localStorage.getItem("mlea.progress.v1")!);
      expect(p.completed).toContain(lessons[0].id);
      expect(p.bookmarks).toContain(lessons[0].id);
      expect(p.notes[lessons[0].id]).toBe("Names refer to objects.");
    });
  });
});
