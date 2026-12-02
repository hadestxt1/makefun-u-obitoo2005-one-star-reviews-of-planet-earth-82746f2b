"""Write a one-line, one-star review of Planet Earth to /output/entry.txt."""

import os


def build_review() -> str:
    opening = "One star:"
    first_complaint = "the floor rearranges itself without warning"
    second_complaint = "gravity charges for every step"
    closing = "and the landlord has never answered"
    review = f"{opening} {first_complaint}, {second_complaint}, {closing}."
    return review


def validate(review: str) -> None:
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")
    if not 1 <= len(review) <= 159:
        raise ValueError("review must be 1 to 159 characters")
    if not review.strip():
        raise ValueError("review must not be only whitespace")


def main() -> None:
    review = build_review()
    validate(review)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(review)


if __name__ == "__main__":
    main()
