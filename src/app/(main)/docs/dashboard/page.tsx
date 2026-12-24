import type { Metadata } from "next";

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";

export const metadata: Metadata = {
  title: "Documentation",
  description: "Project documentation dashboard.",
  alternates: {
    canonical: "/docs/dashboard",
  },
};

export default function Page() {
  return (
    <div className="@container/main flex flex-col gap-4 md:gap-6">
      <Card>
        <CardHeader>
          <CardTitle>Documentation</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-muted-foreground min-h-64 text-sm">Documentation workspace</div>
        </CardContent>
      </Card>
    </div>
  );
}
