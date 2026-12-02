import { Button } from "./Button";

export default {
  title: "Primitives/Button",
  component: Button
};

export const Primary = { args: { variant: "primary", size: "md", children: "Save changes" } };
export const Loading = { args: { variant: "primary", size: "md", isLoading: true, children: "Saving" } };
