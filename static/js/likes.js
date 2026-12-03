document.addEventListener("DOMContentLoaded", function () {

    const likeForms = document.querySelectorAll("[data-like-form]");

    likeForms.forEach(function (form) {

        form.addEventListener("submit", async function (event) {

            event.preventDefault();

            const button = form.querySelector("[data-like-button]");

            const postContainer = form.closest(
                ".post-card, .detail-post"
            );

            const likeCountElement = postContainer.querySelector(
                "[data-like-count]"
            );

            if (button.disabled) {
                return;
            }

            button.disabled = true;

            try {

                const response = await fetch(form.action, {
                    method: "POST",
                    body: new FormData(form),
                    headers: {
                        "X-Requested-With": "XMLHttpRequest"
                    }
                });

                if (!response.ok) {
                    throw new Error("Unable to update like.");
                }

                const data = await response.json();

                // Update button
                if (data.liked) {
                    button.textContent = "♥ Liked";
                    button.classList.add("liked");
                    button.dataset.liked = "true";
                } else {
                    button.textContent = "♡ Like";
                    button.classList.remove("liked");
                    button.dataset.liked = "false";
                }

                // Update like count
                likeCountElement.textContent =
                    `${data.like_count} ${data.like_count === 1 ? "Like" : "Likes"}`;

            } catch (error) {

                console.error(error);
                alert("Something went wrong. Please try again.");

            } finally {

                button.disabled = false;

            }

        });

    });

});