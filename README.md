# Skills 101 Through A Tiny Automation Project

If you want to understand how skills work, this is a great starter project because it is small, concrete, and easy to test.

The idea is simple: a person drops five screenshots into a folder and asks for a clean dataset. The skill understands the request, runs the workflow, and turns messy inputs into a predictable output.

## Why Skills Matter

Skills are powerful because they turn repeated know-how into reusable building blocks.

Instead of rewriting the same long instructions in every conversation, you define the workflow once and reuse it whenever the matching task appears. That gives you a few major benefits:

- reusable across repeated tasks
- loaded dynamically only when relevant
- smaller context footprint than carrying every instruction all the time
- more consistent results for narrow workflows
- easier maintenance because the logic lives in one place
- easier onboarding because new people can study one focused example

This is one of the biggest advantages of skills: they help keep the main conversation lighter. The agent does not need every specialized workflow in active memory at all times. A well-scoped skill can be brought in when needed, used for one job, and kept out of the way when it is not relevant.

## What You Learn From This Example

This project shows the core idea behind a skill:

- take a natural-language request
- map it to a repeatable workflow
- validate the input shape
- produce structured output every time

Instead of teaching skills with a toy "hello world", this example uses a real task:

- crop screenshots to the visible video frame
- rename them to `1.jpg` through `5.jpg`
- create `meta-data.json`
- optionally delete the original source images

That makes it easier to understand why skills are useful. They are not just prompts. They are reusable instructions wrapped around a job that benefits from consistency.

## The Mental Model

Think of a skill as a small operational playbook.

It usually contains:

- a clear trigger or user intent
- rules for what inputs are expected
- steps for how the task should run
- rules for what output should exist at the end

In this example:

- the intent is "turn these raw screenshots into a clean folder"
- the input is a folder with exactly five images plus a movie name
- the process is crop, rename, write metadata, and clean up
- the output is always a folder with `1.jpg` to `5.jpg` and `meta-data.json`

That structure is what makes skills reusable. Once the contract is clear, the same skill can be invoked again and again without re-explaining the full workflow each time.

## Why This Example Works So Well

Good beginner examples have three qualities:

1. the request sounds natural
2. the result is easy to verify
3. the workflow has enough structure that automation helps

This project checks all three boxes.

A user can say something like:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

That sentence is human-friendly, but the result is still strict and machine-checkable.

## Before And After

One reason this project works well as a teaching example is that the transformation is visual. You can immediately see the value of the workflow.

These are real examples from the repository: raw screenshots from `examples/ppc/1402/` and processed outputs from `ppc/1402/`.

<table>
  <tr>
    <td align="center"><strong>Before</strong></td>
    <td align="center"><strong>After</strong></td>
  </tr>
  <tr>
    <td><img src="./examples/ppc/1402/Screenshot_2026-03-17_at_11.15.06_PM-911e3f61-4891-4235-b068-9719e9fa5275.png" alt="Raw screenshot with player chrome and overlays" width="440" /></td>
    <td><img src="../ppc/1402/1.jpg" alt="Processed output cropped to the visible movie frame" width="440" /></td>
  </tr>
  <tr>
    <td><img src="./examples/ppc/1402/Screenshot_2026-03-17_at_11.15.11_PM-fa7e058d-8c04-4958-b52c-168a56311347.png" alt="Second raw screenshot with player controls and preview overlay" width="440" /></td>
    <td><img src="../ppc/1402/2.jpg" alt="Second processed output with cleaner framing" width="440" /></td>
  </tr>
</table>

On the left, the raw input includes player chrome, title bars, timelines, and overlays. On the right, the output is cleaner, more focused, and standardized. That kind of obvious transformation is perfect for learning how skills should be designed: narrow task, clear contract, repeatable outcome.

## Anatomy Of The Project

There are four important pieces:

- `SKILL.md` explains when this workflow should be used and what the agent should do
- `manual_screenshot_folder.py` performs the image processing and file generation
- `requirements.txt` lists the dependency needed to run the workflow
- `pyproject.toml` makes the project installable and gives it a CLI entrypoint

This is a useful pattern for many skills:

- one file explains behavior
- one file performs the task
- one small set of dependencies supports the implementation

It is also a good reminder that skills are not the same thing as scripts. A script does the work. A skill makes that work discoverable, reusable, and easy to trigger from a natural request.

## What The Workflow Does

Given a folder containing five screenshots, the workflow will:

1. detect the visible frame inside each image
2. crop away player chrome and surrounding noise
3. save clean outputs as `1.jpg` through `5.jpg`
4. write `meta-data.json`
5. remove the original screenshot files after validation unless told not to

## Try It Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh"
```

If you install the package form instead:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

Then use the generated CLI entrypoint with the same `--folder` and `--movie` arguments.

To keep the original files:

```bash
python3 manual_screenshot_folder.py --folder ppc/1396 --movie "Sardaar Gabbar Singh" --keep-originals
```

## Example Requests

Natural-language version:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa` and convert them to 1.jpg to 5.jpg with meta-data.json.
```

More explicit version:

```text
I kept 5 screenshots in `ppc/1402`. Use movie name `Jalsa`, crop them to the visible movie frame, create 1.jpg to 5.jpg and meta-data.json, and delete the original Screenshot files afterward.
```

Structured version:

```text
process-screenshot-folder
folder: ppc/1402
movie: Jalsa
```

These examples are useful because they show an important skill-design principle: users should be able to speak naturally, but the workflow should still have clear parameters.

## Input And Output

Typical input:

```text
ppc/1402/
  Screenshot 2026-03-17 at 11.15.06 PM.png
  Screenshot 2026-03-17 at 11.15.11 PM.png
  Screenshot 2026-03-17 at 11.15.24 PM.png
  Screenshot 2026-03-17 at 11.15.47 PM.png
  Screenshot 2026-03-17 at 11.15.55 PM.png
```

Expected output:

```text
ppc/1402/
  1.jpg
  2.jpg
  3.jpg
  4.jpg
  5.jpg
  meta-data.json
```

The metadata file looks like this:

```json
{
  "movie": "Movie Title",
  "contributor": "",
  "twitterId": ""
}
```

## What Makes The Workflow Reliable

The project is intentionally opinionated:

- it expects exactly five source images
- it prefers screenshot-style filenames
- it writes standardized output names
- it always creates the same metadata shape

That is another lesson from skills design: the more precise the contract, the more dependable the result.

## Why This Uses Less Context

Without a skill, you would often repeat the same operational instructions over and over:

- what the input folder should contain
- how many images are expected
- how files should be renamed
- what metadata shape should be produced
- whether originals should be deleted

That repetition consumes attention and context space.

With a skill, those rules live in a reusable definition. The conversation only needs to provide the task-specific details, such as the folder and movie name. This makes the workflow cheaper to reuse mentally and operationally.

In short:

- the general instructions stay in the skill
- the conversation only carries the current request
- the task stays focused instead of bloating the whole session

## Real-World Noise The Workflow Handles

Raw screenshots often include:

- title bars at the top
- playback controls at the bottom
- temporary overlays
- watermarks inside the frame

The workflow is built to crop away the surrounding player UI and keep the visible movie frame as cleanly as possible.

## How To Think About Extending It

Once you understand this example, you can apply the same pattern to other skills:

- rename and normalize uploaded assets
- clean folders before dataset creation
- convert files from one format to another
- validate a directory before a larger pipeline runs

The general idea stays the same: pick a narrow problem, define the input contract, define the output contract, and make the steps repeatable.

## Traits Of A Good Skill

This example also highlights what usually makes a skill successful:

- it solves one clear problem well
- it is easy to tell when it should be used
- it accepts a small number of concrete inputs
- it produces a predictable output shape
- it can be reused without rewriting the instructions
- it reduces noise in the rest of the conversation
- it is easier to improve over time because the behavior is centralized

## Takeaway

If you are new to skills, this project is a strong 101 example because it connects a natural request to a clear, testable workflow.

It teaches the most important idea first: a good skill is not just a clever prompt. It is a dependable operational recipe for doing one useful job well.
