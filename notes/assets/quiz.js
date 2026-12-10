// Shared interactive components for lessons. Include with <script src="../assets/quiz.js" defer></script>.
//
// Multiple choice. Exactly one option has data-correct; feedback appears on first click.
//   <div class="quiz">
//     <p class="q">Question?</p>
//     <button class="opt">Wrong</button>
//     <button class="opt" data-correct>Right</button>
//     <div class="explain">Why.</div>
//   </div>
//
// Recall prompt. Write an answer from memory before the model answer is revealed.
//   <div class="recall">
//     <p class="q">Explain X from memory.</p>
//     <div class="model">Model answer.</div>
//   </div>
//
// Numeric answer. Accepts decimals or fractions ("0.6" or "3/5"). Explanation shows once right, or after 3 tries.
//   <div class="numeric" data-answer="0.6" data-tolerance="0.01">
//     <p class="q">Compute recall@3.</p>
//     <div class="explain">Why.</div>
//   </div>
//
// Score line. Put <p class="score"></p> anywhere; it shows "n / total correct on first try".
(function () {
  function updateScore() {
    const quizzes = document.querySelectorAll(".quiz");
    const right = document.querySelectorAll(".quiz.first-right").length;
    const done = document.querySelectorAll(".quiz.done").length;
    document.querySelectorAll(".score").forEach((el) => {
      el.textContent = done
        ? `${right} / ${quizzes.length} correct on first try (${done} answered)`
        : `${quizzes.length} questions. Your score appears here.`;
    });
  }

  document.querySelectorAll(".quiz").forEach((quiz) => {
    const opts = quiz.querySelectorAll("button.opt");
    opts.forEach((btn) => {
      btn.type = "button";
      btn.addEventListener("click", () => {
        if (quiz.classList.contains("done")) return;
        quiz.classList.add("done");
        const correct = btn.hasAttribute("data-correct");
        if (correct) quiz.classList.add("first-right");
        opts.forEach((o) => {
          o.disabled = true;
          if (o.hasAttribute("data-correct")) o.classList.add("right");
        });
        if (!correct) btn.classList.add("wrong");
        updateScore();
      });
    });
  });

  document.querySelectorAll(".recall").forEach((box) => {
    const model = box.querySelector(".model");
    const ta = document.createElement("textarea");
    ta.placeholder = "Type your answer from memory first. Don't scroll up.";
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = "Compare with the model answer";
    btn.addEventListener("click", () => {
      if (ta.value.trim().length < 15) {
        ta.placeholder = "Write at least a sentence. The effort is what makes it stick.";
        ta.focus();
        return;
      }
      box.classList.add("revealed");
      btn.remove();
    });
    box.insertBefore(ta, model);
    box.insertBefore(btn, model);
  });

  function parseNumber(raw) {
    const s = raw.trim();
    const frac = s.match(/^(-?\d+(?:\.\d+)?)\s*\/\s*(\d+(?:\.\d+)?)$/);
    if (frac) return parseFloat(frac[1]) / parseFloat(frac[2]);
    return s === "" ? NaN : Number(s);
  }

  document.querySelectorAll(".numeric").forEach((box) => {
    const answer = parseFloat(box.dataset.answer);
    const tol = parseFloat(box.dataset.tolerance || "0.001");
    const explain = box.querySelector(".explain");
    const row = document.createElement("div");
    row.className = "numeric-row";
    const input = document.createElement("input");
    input.type = "text";
    input.inputMode = "decimal";
    input.placeholder = "e.g. 0.6 or 3/5";
    const btn = document.createElement("button");
    btn.type = "button";
    btn.textContent = "Check";
    const fb = document.createElement("span");
    fb.className = "fb";
    row.append(input, btn, fb);
    box.insertBefore(row, explain);
    let tries = 0;
    const check = () => {
      const v = parseNumber(input.value);
      if (Number.isNaN(v)) { fb.textContent = "Enter a number or a fraction."; return; }
      tries += 1;
      const ok = Math.abs(v - answer) <= tol;
      box.classList.toggle("right", ok);
      box.classList.toggle("wrong", !ok);
      fb.textContent = ok ? "✓ Correct" : `✗ Not quite (try ${tries}/3)`;
      if (ok || tries >= 3) box.classList.add("done");
    };
    btn.addEventListener("click", check);
    input.addEventListener("keydown", (e) => { if (e.key === "Enter") check(); });
  });

  updateScore();
})();
