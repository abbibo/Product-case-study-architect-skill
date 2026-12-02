import React from "react";

export interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: "primary" | "secondary" | "ghost" | "danger";
  size?: "md" | "lg";
  isLoading?: boolean;
}

export function Button({ variant = "primary", size = "md", isLoading = false, children, disabled, ...rest }: ButtonProps) {
  return (
    <button
      type="button"
      className={`verve-btn verve-btn--${variant} verve-btn--${size}`}
      aria-busy={isLoading}
      disabled={disabled || isLoading}
      {...rest}
    >
      {isLoading ? "Loading..." : children}
    </button>
  );
}
