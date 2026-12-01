import type { Metadata } from "next";
import { notFound } from "next/navigation";
import Practice from "@/components/Practice";
import { figuresFor, getSection, splitTitle, weeks } from "@/lib/bank";

export const dynamicParams = false;

export function generateStaticParams() {
  return weeks.map((w) => ({ id: w.id }));
}

export async function generateMetadata({ params }: { params: Promise<{ id: string }> }): Promise<Metadata> {
  const { id } = await params;
  const sec = getSection(id);
  return { title: sec ? splitTitle(sec.title).label + " · " + splitTitle(sec.title).name : "Week" };
}

export default async function WeekPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const sec = getSection(id);
  if (!sec || sec.id === "mock") notFound();
  const { label, name } = splitTitle(sec.title);
  return <Practice key={sec.id} sec={sec} figures={figuresFor(sec)} label={label} name={name} />;
}
