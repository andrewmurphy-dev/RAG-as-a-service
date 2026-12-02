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

  updateScore();
})();
