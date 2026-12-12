import { createFileRoute } from "@tanstack/react-router";
import { getLocale } from "#/paraglide/runtime";
import { createSeoHead, localizedPageSeo } from "#/lib/seo";
import Hero from "#/components/landing/Hero";
import OpenSourceSection from "#/components/landing/OpenSourceSection";
import AgenticFlowSection from "#/components/landing/AgenticFlowSection";
import CapabilitiesSection from "#/components/landing/CapabilitiesSection";
import RagFlowSection from "#/components/landing/RagFlowSection";
import TeamSetupSection from "#/components/landing/TeamSetupSection";
import WhySelfHosted from "#/components/landing/WhySelfHosted";
import PricingSection from "#/components/landing/PricingSection";
import WaitlistCta from "#/components/landing/WaitlistCta";

const APP_URL = "https://vectora.company";

export const Route = createFileRoute("/")({
  head: () => {
    const seo = localizedPageSeo("home", getLocale());
    return createSeoHead({
      ...seo,
      additionalStructuredData: [
        {
          "@type": "SoftwareApplication",
          name: "Vectora",
          applicationCategory: "DeveloperApplication",
          operatingSystem: ["Windows", "macOS", "Linux"],
          description: seo.description,
          url: APP_URL,
          publisher: { "@id": `${APP_URL}/#organization` },
        },
      ],
    });
  },
  component: LandingPage,
});

function LandingPage() {
  return (
    <>
      <Hero />
      <OpenSourceSection />
      <AgenticFlowSection />
      <CapabilitiesSection />
      <RagFlowSection />
      <TeamSetupSection />
      <WhySelfHosted />
      <PricingSection />
      <WaitlistCta />
    </>
  );
}
