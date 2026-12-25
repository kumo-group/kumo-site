import type { ReactNode } from "react";
import { termsAffiliateSection } from "./terms-affiliate";

export const termsEffectiveDate = "November 26, 2026";

export type TermsSection = {
  title: string;
  content: ReactNode;
};

export const termsSections: TermsSection[] = [
  {
    title: "1. Your Agreement with Kumo",
    content: (
      <>
        <p>
          Your use of the Kumo service is governed by this agreement (the &quot;Terms&quot;).
          &quot;Kumo&quot; means Kumo Data, Inc and its subsidiaries or affiliates involved in
          providing the Kumo Service. The &quot;Kumo Service&quot; means the services Kumo
          makes available through this website, including the website itself, the Kumo Console,
          Kumo Postgres, Kumo Compute, Query Insights, Kumo Studio (including Embeddable
          Kumo Studio as described in Section 19), the Kumo REST API and MCP server, add-ons,
          and any other software or services offered by Kumo, including Beta Services.
        </p>
        <p>
          &quot;Free Tier&quot; refers to the no-cost access tier of the Kumo Services, which
          provides limited usage and features as detailed on the pricing page. Kumo reserves the
          right to modify the scope, availability, and features of the Free Tier at any time without
          prior notice.
        </p>
        <p>
          In order to use the Kumo Services, you must first agree to the Terms. You can agree to
          the Terms by actually using the Kumo Services. You understand and agree that Kumo will
          treat your use of the Kumo Services as acceptance of the Terms from that point onwards.
          Use of the Kumo Services includes provisioning resources through the Kumo command-line
          interface, the Kumo MCP server, or other programmatic means, including through an AI
          agent or other tool acting on your behalf. For example, creating a database with{" "}
          <code>npx create-db</code> is a use of the Kumo Services.
        </p>
        <p>
          You may not use the Kumo Services if (a) you are not of legal age to form a binding
          contract with Kumo, or (b) you are a person barred from receiving the Kumo Services
          under the laws of the United States or other countries including the country in which you
          are resident or from which you use the Kumo Services.
        </p>
        <p>
          You acknowledge that any purchases made are not contingent upon the delivery of any future
          functionality or features.
        </p>
        <p>
          Beta Services are provided &quot;as is&quot; and may contain bugs, errors, or other
          issues. They are subject to significant changes during the development period, may be
          modified or discontinued at any time, are not recommended for mission-critical workloads,
          and any data stored during this period may be wiped upon the conclusion of the beta phase.
        </p>
        <p>The following defined terms are used throughout these Terms:</p>
        <ul>
          <li>
            &quot;Application&quot; means any software, code, service, or workload that you develop,
            deploy, or run using the Kumo Services, including applications hosted on Kumo
            Compute.
          </li>
          <li>
            &quot;Content&quot; has the meaning given in Section 5, and comprises &quot;Customer
            Content&quot; (data, code, files, and other materials that you or your end users submit
            to, store in, or process through the Kumo Services, including data stored in Kumo
            Postgres) and &quot;Kumo Content&quot; (materials that Kumo makes available through
            the Kumo Services).
          </li>
          <li>
            &quot;Beta Services&quot; means products, features, or versions labeled Early Access,
            Preview, Beta, Public Beta, Release Candidate, or Experimental.
          </li>
        </ul>
      </>
    ),
  },
  {
    title: "2. Your Account and Use of the Kumo Services",
    content: (
      <>
        <p>
          You must provide accurate and complete registration information any time you register to
          use the Kumo Services. You are responsible for the security of your passwords and for
          any use of your account. If you become aware of any unauthorized use of your password or
          of your account, you agree to notify Kumo immediately.
        </p>
        <p>
          Your use of the Kumo Services must comply with all applicable laws, regulations and
          ordinances, including any laws regarding the export of data or software.
        </p>
        <p>
          You agree not to (a) access the administrative interface of the Kumo Services by any
          means other than through the interface that is provided by Kumo in connection with the
          Kumo Services, unless you have been specifically allowed to do so in a separate
          agreement with Kumo, or (b) engage in any activity that interferes with or disrupts the
          Kumo Services (or the servers and networks which are connected to the Service).
        </p>
        <p>
          You may use the Kumo Services only to develop and run applications on the Kumo
          infrastructure. You may not use the Kumo Services for the purpose of bringing an
          intellectual property infringement claim against Kumo or for the purpose of creating a
          product or service competitive with the Kumo Services.
        </p>
        <p>
          You are responsible for your end users&apos; use of your Applications and for ensuring
          that their use complies with these Terms, including Section 14 (Acceptable Use).
        </p>
      </>
    ),
  },
  {
    title: "3. Service Policies and Privacy",
    content: (
      <>
        <p>
          The Kumo Services shall be subject to the privacy policy. You agree to the use of your
          data in accordance with Kumo&apos;s privacy policies.
        </p>
        <p>
          To the extent that Kumo processes personal data on your behalf in providing the Kumo
          Services, Kumo acts as your processor (or service provider, as applicable), and that
          processing is governed by Kumo&apos;s Data Processing Agreement (the &quot;DPA&quot;),
          which forms part of these Terms. The DPA is available for download from the Compliance
          section of the Kumo Console. In the event of any conflict between these Terms and the
          DPA concerning the processing of personal data, the DPA shall prevail.
        </p>
        <p>
          You agree to protect the privacy and legal rights of the end users of your application.
          You must obtain necessary consents under applicable data protection laws, and provide
          adequate privacy notices disclosing information about end-user data visibility to your
          applications and to Kumo.
        </p>
        <p>
          Usage data from Early Access products may be used to support improvements and bug fixes.
        </p>
      </>
    ),
  },
  {
    title: "4. Fees for Use of the Kumo Services",
    content: (
      <>
        <p>
          Subject to the Terms, the Kumo Services are provided to you without charge up to certain
          limits. Usage over these limits requires your purchase of additional resources or
          services. The pricing for additional resources and services can be found on the Kumo
          pricing page.
        </p>
        <p>
          For all purchased resources and services, Kumo will bill your credit card on a monthly
          basis. Late payments bear interest at the rate of 1.5% per month (or the highest rate
          permitted by law, if less). Charges are exclusive of taxes. You are responsible for paying
          all taxes and government charges. Kumo reserves the right to discontinue service for
          late payment.
        </p>
        <p>
          Any refunds remain at Kumo&apos;s sole discretion and are provided in credit form only.
          Card information may be shared with payment processors and credit agencies.
        </p>
        <p>
          Kumo may change its fees and payment policies by notifying you at least fifteen (15)
          days before the beginning of the billing cycle in which such change will take effect. Free
          Tier and Starter Plan modifications take immediate effect via pricing page updates.
        </p>
        <p>
          You may not create multiple accounts to avoid fees or bypass usage limits. Kumo may
          consolidate accounts or require upgrades in such cases.
        </p>
        <p>
          Annual subscriptions run for 12 months with automatic renewal absent 30-day cancellation
          notice. Annual plans require full upfront payment with no refunds. Reminder emails arrive
          35-45 days before renewal. Cancellation requires notice 30 days before the renewal date.
          Subscription term modifications receive 60 days&apos; email notice.
        </p>
        <p>
          Free Tier access depends on usage limits and feature availability. Kumo may suspend
          abusive users and restrict support or premium features to paid plans.
        </p>
        <p>
          Usage-based services, including Kumo Compute, are billed according to metered usage,
          such as requests, provisioned memory, active CPU time, and outbound bandwidth, at the
          rates on the pricing page. Where a spend limit applies to your account, Kumo may pause
          or restrict your Applications, databases, or other resources when the limit is reached.
          Beta Services may be provided free of charge or at reduced rates, and Kumo may begin
          charging for them by giving you at least fifteen (15) days&apos; notice.
        </p>
        <p>
          Fees for the Kumo Services may also be billed through authorized resellers or
          marketplace partners (for example, Kumo Postgres purchased through Vercel). In such
          cases, the reseller&apos;s payment terms govern billing and payment mechanics, while these
          Terms continue to govern your use of the Kumo Services.
        </p>
      </>
    ),
  },
  {
    title: "5. Content on the Kumo Services and Take Down Obligations",
    content: (
      <>
        <p>
          You understand that all information (such as data files, written text, computer software,
          music, audio files or other sounds, photographs, videos or other images) which you may
          have access to as part of, or through your use of, the Kumo Services are the sole
          responsibility of the person from which such content originated. All such information is
          referred to as the &quot;Content.&quot;
        </p>
        <p>
          Kumo reserves the right (but shall have no obligation) to remove any or all Content from
          the Kumo Services. You agree to immediately take down any Content that violates{" "}
          <a href="#14.-acceptable-use">Section 14 (Acceptable Use)</a>, including pursuant to a
          take down request from Kumo. In the event that you elect not to comply with a request
          from Kumo to take down certain Content, Kumo reserves the right to directly take down
          such Content or to disable Applications. Where required by applicable law, removals of
          Content and disablement of Applications are subject to the statement of reasons described
          in Section 21.
        </p>
        <p>
          You agree that you are solely responsible for (and that Kumo has no responsibility to
          you or to any third party for) the Application or any Content that you create, transmit or
          display while using the Kumo Services and for the consequences of your actions
          (including any loss or damage which Kumo may suffer) by doing so.
        </p>
        <p>
          You agree that Kumo has no responsibility or liability for the deletion or failure to
          store any Content and other communications maintained or transmitted through use of the
          Service. You are solely responsible for securing and backing up your applications and any
          data.
        </p>
      </>
    ),
  },
  {
    title: "6. Proprietary Rights",
    content: (
      <>
        <p>
          You acknowledge and agree that Kumo (or Kumo&apos;s licensors) own all legal right,
          title and interest in and to the Kumo Services, including any intellectual property
          rights which subsist in the Kumo Services (whether those rights happen to be registered
          or not, and wherever in the world those rights may exist).
        </p>
        <p>
          Kumo acknowledges and agrees that it obtains no right, title or interest from you (or
          your licensors) under these Terms in or to any Content or Applications that you create,
          submit, post, transmit or display on, or through, the Kumo Services, including any
          intellectual property rights which subsist in that Content and the Application (whether
          those rights happen to be registered or not, and wherever in the world those rights may
          exist). Unless you have agreed otherwise in writing with Kumo, you agree that you are
          responsible for protecting and enforcing those rights and that Kumo has no obligation to
          do so on your behalf.
        </p>
      </>
    ),
  },
  {
    title: "7. License from Kumo and Restrictions",
    content: (
      <>
        <p>
          Kumo gives you a personal, worldwide, royalty-free, non-assignable and non-exclusive
          license to use the software provided to you by Kumo as part of the Kumo Services as
          provided to you by Kumo. This license is for the sole purpose of enabling you to use and
          enjoy the benefit of the Kumo Services as provided by Kumo, in the manner permitted by
          the Terms.
        </p>
        <p>
          You may not (and you may not permit anyone else to): (a) copy, modify, create a derivative
          work of, reverse engineer, decompile or otherwise attempt to extract the source code of
          the Kumo Services or any part thereof, unless this is expressly permitted or required by
          law, or unless you have been specifically told that you may do so by Kumo, in writing;
          (b) attempt to disable or circumvent any security mechanisms used by the Kumo Services
          or any applications running on the Kumo Services; or (c) use the Kumo Services in any
          manner that would subject Kumo&apos;s intellectual property or technology to any other
          license terms.
        </p>
        <p>
          Open source software licenses for components of the Kumo Services released under an open
          source license constitute separate written agreements. To the limited extent that the open
          source software licenses expressly supersede these Terms, the open source licenses govern
          your agreement with Kumo for the use of the components of the Kumo Services released
          under an open source license.
        </p>
      </>
    ),
  },
  {
    title: "8. License from You",
    content: (
      <>
        <p>
          Kumo claims no ownership or control over any Content or Application. You retain
          copyright and any other rights you already hold in the Content and/or Application, and you
          are responsible for protecting those rights, as appropriate.
        </p>
        <p>
          By submitting, posting or displaying the Content on or through the Kumo Services you
          give Kumo a worldwide, royalty-free, and non-exclusive license to reproduce, adapt,
          modify, translate, publish, publicly perform, publicly display and distribute such Content
          for the sole purpose of enabling Kumo to provide you with the Kumo Services.
        </p>
        <p>
          By adding a collaborator to your Application, you hereby grant to that user a
          non-exclusive, royalty-free, non-transferable license, with no right to sub-license, to
          use, display, perform, reproduce, modify, publish, distribute, list information regarding,
          edit, translate and analyze such Application(s) and Content as permitted by the relevant
          Kumo Services functionality or features for the sole purpose of collaborating on
          development of the Application(s).
        </p>
        <p>
          You may choose to or we may invite you to submit comments or ideas about the Kumo
          Services, including without limitation about how to improve the Kumo Services or our
          products (&quot;Ideas&quot;). By submitting any Idea, you agree that your disclosure is
          gratuitous, unsolicited and without restriction and will not place Kumo under any
          fiduciary or other obligation, and that we are free to use the Idea without any additional
          compensation to you, and/or to disclose the Idea on a non-confidential basis or otherwise
          to anyone.
        </p>
        <p>
          Kumo, in its sole discretion, may use your trade names, trademarks, service marks,
          logos, domain names and other distinctive brand features in presentations, marketing
          materials, customer lists, financial reports and website listings for the purposes of
          advertising and publicizing your use of the Kumo Services.
        </p>
      </>
    ),
  },
  {
    title: "9. Modification and Termination of the Kumo Services",
    content: (
      <>
        <p>
          Kumo is constantly innovating in order to provide the best possible experience for its
          users. You acknowledge and agree that the form and nature of the Kumo Services which
          Kumo provides may change from time to time without prior notice to you, subject to the
          terms in Section 4. Changes to the form and nature of the Kumo Services will be
          effective with respect to all versions of the Kumo Services; examples of changes to the
          form and nature of the Kumo Services include without limitation changes to fee and
          payment policies, security patches, added functionality, and other enhancements.
        </p>
        <p>
          You may terminate these Terms at any time by canceling your account on the Kumo
          Services. You will not receive any refunds if you cancel your account.
        </p>
        <p>
          You agree that Kumo, in its sole discretion and for any or no reason, may terminate your
          account or any part thereof. You agree that any termination of your access to the Kumo
          Services may be without prior notice, and you agree that Kumo will not be liable to you
          or any third party for such termination.
        </p>
        <p>
          Kumo may suspend or disable an Application, a Kumo Compute deployment, a Kumo
          Postgres database, or any other resource provisioned through the Kumo Services that
          violates Section 14 (Acceptable Use), poses a security or operational risk to the Kumo
          Services or to other customers, or exposes Kumo to legal liability. Where required by
          applicable law, Kumo will provide notice and a statement of reasons as described in
          Section 21. Kumo may act immediately and without prior notice where the risk is severe,
          such as child sexual abuse material or active attack infrastructure.
        </p>
        <p>
          For Free Tier users, Kumo may discontinue access with reasonable opportunities for
          upgrade or data export. You are solely responsible for exporting your Content prior to
          termination of your account for any reason, provided that if Kumo terminates your
          account, Kumo will provide you a reasonable opportunity to retrieve your Content.
        </p>
        <p>
          Upon any termination of the Kumo Services or your account these Terms will also
          terminate, but Sections 6, 9, 10, 11, 12, 16, 18, and 22 shall continue to be effective
          after these Terms are terminated.
        </p>
      </>
    ),
  },
  {
    title: "10. Exclusion of Warranties",
    content: (
      <>
        <p>
          Nothing in these Terms, including Sections 10 and 11, shall exclude or limit Kumo&apos;s
          warranty or liability for losses which may not be lawfully excluded or limited by
          applicable law.
        </p>
        <p>
          You expressly understand and agree that your use of the Kumo Services is at your sole
          risk and that the Kumo Services are provided &quot;as is&quot; and &quot;as
          available.&quot;
        </p>
        <p>
          Kumo, its subsidiaries and affiliates, and its licensors make no express warranties and
          disclaim all implied warranties regarding the Kumo Services, including implied
          warranties of merchantability, fitness for a particular purpose and non-infringement.
          Without limiting the generality of the foregoing, Kumo, its subsidiaries and affiliates,
          and its licensors do not represent or warrant to you that (a) your use of the Kumo
          Services will meet your requirements, (b) your use of the Kumo Services will be
          uninterrupted, timely, secure or free from error, or (c) data provided through the Kumo
          Services will be accurate.
        </p>
        <p>
          Free Tier users receive no guaranteed support response times, uptime, or feature
          availability. The service is provided &quot;as is&quot; and may be deprioritized during
          periods of high load or maintenance. Beta Services are provided &quot;as is&quot; and may
          have bugs or issues.
        </p>
      </>
    ),
  },
  {
    title: "11. Limitation of Liability",
    content: (
      <>
        <p>
          You expressly understand and agree that Kumo, its subsidiaries and affiliates, and its
          licensors shall not be liable to you for any direct, indirect, incidental, special
          consequential or exemplary damages which may be incurred by you, however caused and under
          any theory of liability. This shall include, but not be limited to, any loss of profit
          (whether incurred directly or indirectly), any loss of goodwill or business reputation,
          any loss of data suffered, cost of procurement of substitute goods or services, or other
          intangible loss.
        </p>
        <p>
          The limitations on Kumo&apos;s liability to you shall apply whether or not Kumo has
          been advised of or should have been aware of the possibility of any such losses arising.
        </p>
        <p>
          Third-party infrastructure provider outages exempt Kumo from liability. Refunds or
          credits do not apply when downtime stems from third-party failures.
        </p>
      </>
    ),
  },
  {
    title: "12. Indemnification",
    content: (
      <p>
        You agree to hold harmless, defend and indemnify Kumo, and its subsidiaries, affiliates,
        officers, agents, employees, advertisers, licensors, suppliers or partners from and against
        any third party claim arising from or in any way related to (a) your breach of the Terms,
        (b) your use of the Kumo Services, (c) your violation of applicable laws, rules or
        regulations in connection with the Kumo Services, or (d) your Content or your Application,
        including any liability or expense arising from all claims, losses, damages (actual and
        consequential), suits, judgments, litigation costs and attorneys&apos; fees, of every kind
        and nature.
      </p>
    ),
  },
  {
    title: "13. Copyright Policy",
    content: (
      <>
        <p>
          It is Kumo&apos;s policy to respond to notices of alleged copyright infringement that
          comply with the United States&apos; Digital Millennium Copyright Act (DMCA) or other
          applicable copyright laws, and to terminate, in appropriate circumstances, the accounts of
          repeat infringers. Kumo reserves the right to remove Content or disable Applications
          upon receiving valid infringement notices.
        </p>
        <p>
          Notices of claimed copyright infringement should be sent to Kumo&apos;s designated
          agent:
        </p>
        <p>
          Copyright Agent
          <br />
          Kumo Data, Inc.
          <br />
          251 Little Falls Drive
          <br />
          Wilmington, New Castle, Delaware 19808
          <br />
          Email: <a href="mailto:abuse@prisma.io">abuse@prisma.io</a>
        </p>
        <p>A copyright infringement notice must include:</p>
        <ul>
          <li>Identification of the copyrighted work claimed to have been infringed</li>
          <li>
            Identification of the material claimed to be infringing and information reasonably
            sufficient to permit Kumo to locate it, such as a URL
          </li>
          <li>
            Your contact information, including your name, address, telephone number, and email
            address
          </li>
          <li>
            A statement that you have a good-faith belief that use of the material in the manner
            complained of is not authorized by the copyright owner, its agent, or the law
          </li>
          <li>
            A statement that the information in the notice is accurate and, under penalty of
            perjury, that you are authorized to act on behalf of the copyright owner
          </li>
          <li>Your physical or electronic signature</li>
        </ul>
        <p>
          If your Content or Application was removed or disabled as a result of an infringement
          notice and you believe this was the result of a mistake or misidentification, you may
          submit a counter-notice to the same contact containing the information required by 17
          U.S.C. § 512(g)(3). Kumo will forward a valid counter-notice to the person who submitted
          the original notice. Unless that person informs Kumo that they have filed an action
          seeking a court order, Kumo may restore the removed material not less than ten (10) and
          not more than fourteen (14) business days after receiving the counter-notice.
        </p>
      </>
    ),
  },
  {
    title: "14. Acceptable Use",
    content: (
      <>
        <p>
          You agree not to use the Kumo Services to host or transmit any content that is unlawful,
          harmful, or otherwise objectionable. Kumo reserves the right to terminate accounts that
          violate this acceptable use policy, which may change at Kumo&apos;s discretion.
        </p>
        <p>Prohibited Content includes, but is not limited to:</p>
        <ul>
          <li>Content that infringes third-party intellectual property</li>
          <li>Excessively profane content</li>
          <li>Content promoting hate, violence, or racial intolerance</li>
          <li>Content advancing hacking or cracking</li>
          <li>Content furthering illegal activity</li>
          <li>Drug paraphernalia content</li>
          <li>Phishing or malicious content</li>
          <li>
            Child sexual abuse material (CSAM) or any content that sexually exploits or endangers
            minors. Kumo applies a zero-tolerance policy and reports apparent child sexual
            exploitation to the relevant authorities
          </li>
          <li>
            Non-consensual intimate imagery, including sexually explicit synthetic or manipulated
            images of real people
          </li>
          <li>Content that promotes or facilitates terrorism or violent extremism</li>
          <li>Any other material that violates criminal laws or third-party rights</li>
        </ul>
        <p>Prohibited Actions include:</p>
        <ul>
          <li>Violating the legal rights of others</li>
          <li>Promoting illegal activity</li>
          <li>
            Using the service for unlawful, invasive, infringing, defamatory, or fraudulent purposes
          </li>
          <li>Intentional distribution of viruses or malware</li>
          <li>Interfering with or disrupting the Kumo Services</li>
          <li>Circumventing security measures</li>
          <li>Generating spam</li>
          <li>
            Cryptocurrency mining or other proof-of-work computation without Kumo&apos;s prior
            written authorization
          </li>
          <li>Operating open proxies, open mail relays, or VPN or Tor exit nodes</li>
          <li>Originating denial-of-service attacks or operating booter or stresser services</li>
          <li>Operating spam infrastructure or sending bulk unsolicited messages</li>
          <li>
            Hosting phishing pages, distributing malware, or operating command-and-control
            infrastructure
          </li>
          <li>Scanning or testing the security of third-party systems without authorization</li>
          <li>
            Abusing bandwidth or egress, such as operating proxy farms or large-scale scraping
            relays
          </li>
          <li>Circumventing usage metering or quotas</li>
          <li>
            Deploying or operating AI systems for practices prohibited by applicable law, such as
            the prohibited AI practices under the EU Artificial Intelligence Act
          </li>
        </ul>
        <p>
          This section applies to Applications deployed on Kumo Compute, to data and files stored
          in Kumo Postgres or elsewhere in the Kumo Services, and to your end users&apos; use of
          your Applications; you are responsible for your end users&apos; compliance. To report a
          violation of this section, use the Report Abuse link in the footer of prisma.io or email{" "}
          <a href="mailto:abuse@prisma.io">abuse@prisma.io</a>. Section 21 describes how Kumo
          handles reports.
        </p>
        <p>Beta Services are also subject to these restrictions.</p>
      </>
    ),
  },
  {
    title: "15. Fair Use",
    content: (
      <>
        <p>
          Fair Use guidelines ensure equitable access for all customers, applying to primary account
          holders, administrators, and end-users. Usage limits may apply to API calls, storage, user
          accounts, data processing, request volume, provisioned memory, active CPU time, outbound
          bandwidth, and connection counts to optimize performance.
        </p>
        <p>Prohibited activities include:</p>
        <ul>
          <li>Circumventing account limitations</li>
          <li>Sharing credentials beyond authorized users</li>
          <li>Using the service for illegal purposes</li>
          <li>Deliberately degrading service performance</li>
        </ul>
        <p>
          Automated scripts or bots accessing the Service must be approved in advance and comply
          with our API usage guidelines.
        </p>
        <p>
          Kumo monitors usage to enforce compliance. Enforcement responses may include usage
          discussions, feature limitations, suspension, plan upgrade requirements, and Free Tier
          access restriction or termination for abuse. Repeated or severe violations may result in
          account termination.
        </p>
        <p>
          Policy updates appear on the website and users receive notifications. Questions may be
          directed to <a href="mailto:legal@prisma.io">legal@prisma.io</a>. To report abuse, email{" "}
          <a href="mailto:abuse@prisma.io">abuse@prisma.io</a>.
        </p>
      </>
    ),
  },
  {
    title: "16. Other Content",
    content: (
      <>
        <p>
          The Kumo Services may include hyperlinks to other web sites or content or resources.
          Kumo may have no control over any web sites or resources which are provided by companies
          or persons other than Kumo.
        </p>
        <p>
          You acknowledge and agree that Kumo is not responsible for the availability of any such
          external sites or resources, and does not endorse any advertising, products or other
          materials on or available from such web sites or resources.
        </p>
        <p>
          You acknowledge and agree that Kumo is not liable for any loss or damage which may be
          incurred by you as a result of the availability of those external sites or resources, or
          as a result of any reliance placed by you on the completeness, accuracy or existence of
          any advertising, products or other materials on, or available from, such web sites or
          resources.
        </p>
      </>
    ),
  },
  {
    title: "17. Changes to the Terms",
    content: (
      <>
        <p>
          Kumo may make changes to the Terms from time to time. When these changes are made,
          Kumo will make a new copy of these Terms available on this page.
        </p>
        <p>
          You understand and agree that if you use the Kumo Services after the date on which the
          Terms have changed, Kumo will treat your use as acceptance of the updated Terms.
        </p>
        <p>
          If a modification is material, Kumo will provide at least seven (7) days&apos; notice
          before the new terms take effect. What constitutes a material modification will be
          determined at Kumo&apos;s sole discretion. If you do not agree to the modified Terms,
          you should discontinue your use of the Kumo Services.
        </p>
      </>
    ),
  },
  {
    title: "18. General Legal Terms",
    content: (
      <>
        <p>
          The Terms constitute the whole legal agreement between you and Kumo and govern your use
          of the Kumo Services (but excluding any services which Kumo may provide to you under a
          separate written agreement), and completely replace any prior agreements between you and
          Kumo in relation to the Kumo Services.
        </p>
        <p>
          There are no third party beneficiaries to these Terms. The parties are independent
          contractors. The Terms do not create an agency, partnership or joint venture.
        </p>
        <p>
          If Kumo provides you with a translation of the English language version of these Terms,
          the English language version of these Terms will control if there is any conflict.
        </p>
        <p>
          You agree that Kumo may provide you with notices, including those regarding changes to
          the Terms, by email, regular mail, or postings on the Kumo Services. By providing Kumo
          your email address, you consent to our using the email address to send you any notices.
        </p>
        <p>
          You agree that if Kumo does not exercise or enforce any legal right or remedy which is
          contained in the Terms (or which Kumo has the benefit of under any applicable law), this
          will not be taken to be a formal waiver of Kumo&apos;s rights and that those rights or
          remedies will still be available to Kumo.
        </p>
        <p>
          Kumo shall not be liable for failing or delaying performance of its obligations
          resulting from any condition beyond its reasonable control, including but not limited to,
          governmental action, acts of terrorism, earthquake, fire, flood or other acts of God,
          labor conditions, power failures, and Internet disturbances.
        </p>
        <p>
          The Terms, and your relationship with Kumo under the Terms, shall be governed by the
          laws of the State of California without regard to its conflict of laws provisions. You and
          Kumo agree to submit to the exclusive jurisdiction of the courts located within the
          county of Santa Clara, California to resolve any legal matter arising from the Terms.
        </p>
        <p>
          Neither party may assign any of its rights or obligations under these Terms, whether by
          operation of law or otherwise, without the prior written consent of the other party (not
          to be unreasonably withheld).
        </p>
      </>
    ),
  },
  {
    title: "19. Embeddable Kumo Studio",
    content: (
      <>
        <p>
          Embeddable Kumo Studio is free, licensed under the Apache 2.0 License, and may be used
          in both development and production environments. Kumo branding does not need to remain
          visible, and you may remove or replace it without a commercial license.
        </p>
        <p>
          Embeddable Kumo Studio operates as client-side software. Kumo will have no liability
          or responsibility for any loss, corruption, unauthorized disclosure, or misuse of data
          arising from user or end-user misuse.
        </p>
        <p>
          Users bear sole responsibility for regulatory compliance, especially in regulated sectors.
          Kumo disclaims all compliance-related warranties. Users acknowledge that Embeddable
          Kumo Studio is not designed for regulated industries (such as healthcare or finance) and
          assume full compliance responsibility.
        </p>
        <p>
          Embeddable Kumo Studio includes telemetry collection to support service improvements.
          Repository contributors license their contributions under Apache 2.0, granting Kumo
          usage, modification, and distribution rights.
        </p>
      </>
    ),
  },
  {
    title: "20. Hosting Services",
    content: (
      <>
        <p>
          Kumo Compute allows you to deploy and run Applications on infrastructure managed by
          Kumo. You are solely responsible for the code you deploy, including its dependencies,
          security patches and updates, its behavior, and its end users. Kumo manages the
          underlying infrastructure. Kumo has no obligation to monitor, and does not endorse, the
          Applications you deploy or the Content you store, but may act on them as described in
          Sections 9, 14, and 21.
        </p>
        <p>
          Default application URLs, such as subdomains of prisma.build, are provided at
          Kumo&apos;s discretion and may be changed or reclaimed upon termination or suspension of
          your account or Application. By connecting a custom domain, you represent and warrant that
          you own or control that domain. Preview environments, including their Applications and
          databases, may be reclaimed automatically after a period of inactivity, as described in
          the documentation.
        </p>
        <p>
          Kumo Postgres provides managed database services. You control, and are solely
          responsible for, the Customer Content stored in your databases, including any personal
          data of your end users and any consents or notices required to collect and process it.
          Kumo processes personal data contained in Customer Content on your behalf in accordance
          with the DPA described in Section 3.
        </p>
        <p>
          You are responsible for the files and other Customer Content you store using the Kumo
          Services, and for any access you grant to them, including through access keys,
          credentials, and shared or presigned URLs.
        </p>
        <p>
          The Kumo Services are offered from the regions listed in the documentation. Region
          selection determines where your resources are provisioned but does not by itself create a
          data-residency commitment.
        </p>
        <p>
          Kumo may suspend or disable Applications, databases, and other resources as described in
          Section 9. Beta Services used as part of these services are also subject to the Beta
          Services terms in Section 1.
        </p>
      </>
    ),
  },
  {
    title: "21. Reporting Abuse and Illegal Content",
    content: (
      <>
        <p>
          To report abuse, illegal content, or copyright infringement on the Kumo Services, use
          the <a href="mailto:abuse@prisma.io">Report Abuse</a> link in the footer of prisma.io or
          email abuse@prisma.io directly. Anyone may submit a report, whether or not they are a
          Kumo customer.
        </p>
        <p>To help Kumo act on your report, please include:</p>
        <ul>
          <li>
            The location of the content, such as the URL of the Application or resource concerned
          </li>
          <li>An explanation of why you believe the content is illegal or violates these Terms</li>
          <li>
            Your name and email address, unless the report concerns child sexual abuse material or
            another category for which anonymous reporting is permitted
          </li>
          <li>
            A statement that you believe, in good faith, that the information in your report is
            accurate and complete
          </li>
        </ul>
        <p>
          Where you provide contact details, Kumo will confirm receipt of your report and inform
          you of its decision. Reports are reviewed, and moderation decisions are made, by Kumo
          personnel. Kumo does not currently use automated tools to detect, identify, or act
          against illegal content or content that violates these Terms. If Kumo introduces such
          tools, it will describe them in this Section.
        </p>
        <p>
          When Kumo removes Content or suspends or disables an Application, a Kumo Compute
          deployment, a Kumo Postgres database, any other resource provisioned through the Kumo
          Services, or an account because of illegal content or a violation of Section 14
          (Acceptable Use), Kumo will, where required by applicable law, provide the affected user
          with a statement of the facts and grounds for the decision. You can ask Kumo to review a
          decision by replying to the statement of reasons, and you may also seek redress before the
          courts.
        </p>
        <p>
          Sections 5, 14, and this Section 21 together describe Kumo&apos;s content moderation
          policies for the purposes of applicable law, including the EU Digital Services Act.{" "}
          <a href="mailto:abuse@prisma.io">abuse@prisma.io</a> is Kumo&apos;s single point of
          contact for communications with member state authorities, the European Commission, and the
          European Board for Digital Services, and the point of contact for recipients of the
          service. Communications may be sent in English or German.
        </p>
        <p>
          If Kumo becomes aware of information giving rise to a suspicion that a criminal offense
          involving a threat to the life or safety of a person has taken place, is taking place, or
          is likely to take place, Kumo will promptly inform the relevant law enforcement or
          judicial authorities.
        </p>
        <p>
          Kumo reports apparent child sexual exploitation, including child sexual abuse material,
          to the National Center for Missing &amp; Exploited Children (NCMEC) and to other
          authorities as required by applicable law, including 18 U.S.C. § 2258A.
        </p>
      </>
    ),
  },
  {
    title: "22. Switching and Data Portability",
    content: (
      <>
        <p>
          Exportable data means the Customer Content that you own or control and that you or your
          end users have uploaded to and stored in the Kumo Services. Exportable data does not
          include, and Kumo does not guarantee the export of, Kumo&apos;s own metrics, logs,
          configuration, or infrastructure and service setup details, any other data specific to the
          internal functioning of the Kumo Services, or any intellectual property of Kumo.
          Exportable data also does not include credentials or other secrets that you supply, such
          as environment variable values, which are stored in a form that cannot be retrieved; you
          are responsible for retaining your own copies.
        </p>
        <p>
          You may export your exportable data at any time. Kumo will make it available in a
          structured, commonly used, and machine-readable format and will provide reasonable
          assistance for migrations to another provider or to on-premises infrastructure.
        </p>
        <p>
          Where the EU Data Act applies to your use of the Kumo Services and you ask to switch to
          another provider or to on-premises infrastructure, Kumo will:
        </p>
        <ul>
          <li>
            Start the switching process within a notice period of no more than two (2) months from
            your request
          </li>
          <li>
            Complete the transition within thirty (30) calendar days. If this is technically
            unfeasible, Kumo will tell you within fourteen (14) working days and may extend the
            transition to no more than seven (7) months
          </li>
          <li>
            Keep your exportable data available for retrieval for at least thirty (30) calendar days
            after the transition
          </li>
          <li>
            Erase your exportable data and digital assets after the retrieval period ends, provided
            the switch has been completed successfully
          </li>
        </ul>
        <p>
          Kumo does not impose any termination fee, exit fee, or other charge for terminating
          these Terms or for switching to another provider or to on-premises infrastructure.
          Throughout any switching process, standard service fees continue to apply to your actual
          use of the Kumo Services, including metered usage such as outbound bandwidth, at the
          rates set out on the pricing page. Fees prepaid for a subscription term remain subject to
          Section 4.
        </p>
        <p>
          Notwithstanding the foregoing, where the EU Data Act applies to your use of the Kumo
          Services, data egress charges for data exported as part of a switching process shall be
          charged at cost until 12 January 2027, and from 12 January 2027 Kumo shall not impose
          such charges.
        </p>
      </>
    ),
  },
  termsAffiliateSection,
];
