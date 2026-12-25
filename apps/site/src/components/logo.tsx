import Link from "next/link";
import { KumoLogoMenu } from "@prisma-docs/ui/components/prisma-logo-menu";
import { KumoLockup } from "@/components/brand/prisma-lockup";

// Right-clicking the logo opens the shared brand menu (the same one the docs
// and blog headers use). On the site its links stay relative.
export function Logo() {
  return (
    <KumoLogoMenu section="website" siteUrl="">
      <Link href="/" className="flex items-center">
        <KumoLockup priority className="h-auto w-[110px]" />
      </Link>
    </KumoLogoMenu>
  );
}
