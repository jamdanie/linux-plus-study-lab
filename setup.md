# Open a Linux terminal

If you’ve never seen a command prompt before, look for the blinking cursor. Type the contents of one line and press Enter. Leave out any prompt you see before the cursor. When you get a fresh prompt, the shell is ready for another command.

**Two ways to start**

- [Try the examples without downloading the guide](commands.md) once you have Bash open.
- [Get the study files](#run-the-quiz) for the scored games and quiz.

Want to try one lab without installing software? [Open a free browser terminal](practice.md).

**Already using Ubuntu?** Open Terminal and type `bash`. You can start Chapter 1. These first labs use ordinary Linux commands and temporary practice files. Keep the same terminal open for the whole chapter so its variables stay available.

**On Windows 11 or Windows 10 version 2004 (build 19041) or later?** Open PowerShell and enter `wsl -l -v`. If Ubuntu is listed, open Ubuntu from the Start menu. For a first installation, open PowerShell as administrator, enter `wsl --install`, and restart Windows when prompted. Open Ubuntu and choose a Linux username and password when asked. The password prompt stays blank as you type. [Microsoft's WSL setup guide](https://learn.microsoft.com/en-us/windows/wsl/install)

Run these next two commands **inside Ubuntu**:

```bash
whoami
pwd
```

The first line of output should be your Linux username. The second shows your working directory. If your prompt starts with `PS C:\`, open Ubuntu before running the lab. You won't need administrator access inside Linux for these chapters.

A terminal window is enough for these labs. Packet Tracer can help you draw a network later. For now, seeing paths, matching lines, and disk usage change as you type is the point of the exercise.

[Start Chapter 1](chapters/01-terminal.md)

## Check what this terminal can run

For the new exercises, run `command -v awk sort uniq python3 dpkg-query` inside Linux. Each line names an available program. The pipeline puzzle uses sort and uniq, and the rack calculation uses awk. If dpkg-query is absent on a different distribution, use the Ubuntu playground for the package exercise. [Choose a practice space](practice.md)

## Run the quiz

In Ubuntu or WSL, check for Git and Python 3.9 or newer. Use the [browser cards](review/README.md) if either tool is missing.

```bash
git --version
python3 --version
```

For a new checkout, run the next two lines once. If you already have the current repository, open its top directory instead.

```bash
git clone https://github.com/jamdanie/linux-plus-study-lab.git
cd linux-plus-study-lab
```

```bash
python3 review/quiz.py --topic chapter_01 --count 1
```

Expect one question about paths. Type one letter and press Enter. To finish after a miss, press Enter at the retry prompt. Run the same command again for a fresh round. The quiz reads the local deck and needs no account or package installation. [Select another topic](review/README.md#terminal-quiz).

## Launch your first game

From the directory where the quiz worked, [open the First Shift instructions](games/first-shift/README.md) next to your terminal. Begin with the first block. A path starting with /tmp and two shift folders mean the game is ready. If Bash says it can’t find shift.py, run `pwd` and `ls games/first-shift` from your checkout. You should see the script beside README.md.
